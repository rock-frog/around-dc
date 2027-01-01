#!/usr/bin/env python3
"""Find new weekend picks for Around DC with an AI model and update events.json.

The model searches the web for real events in the DC region over the next two
weeks and answers with JSON in the app's format. Every pick is checked (dates,
https link, region bounds, known kind and area) before it is kept.

Providers:
  anthropic (default)  Claude through the Anthropic API, with web search.
                       Credentials: `ant auth login` or ANTHROPIC_API_KEY.
  openai               OpenAI's Responses API with web search.
                       Credentials: OPENAI_API_KEY. Set --model too.

Examples:
  python3 scripts/find_picks.py --dry-run          # print the prompt, call nothing
  python3 scripts/find_picks.py                    # merge new picks into events.json
  python3 scripts/find_picks.py --replace          # keep only freshly found picks
  python3 scripts/find_picks.py --from-file reply.txt   # parse a saved model reply

Settings can also come from the environment: AROUND_DC_PROVIDER, AROUND_DC_MODEL.
"""

import argparse
import datetime as dt
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EVENTS = ROOT / "data" / "events.json"

KINDS = ["Jazz", "Comedy", "Theater", "Market", "Skating", "Lights", "Exhibit",
         "Sports", "Festival", "Outdoors", "Food & drink", "Class", "Perfume"]
AREAS = ["DC", "Northern Virginia", "Baltimore", "Maryland suburbs",
         "Annapolis & Southern MD"]
# Rough box around the region the app covers.
LAT_MIN, LAT_MAX, LNG_MIN, LNG_MAX = 37.8, 39.8, -78.2, -75.9

DEFAULT_MODELS = {"anthropic": "claude-opus-5-6"}


def build_prompt(today, days, existing, liked, disliked, want):
    end = today + dt.timedelta(days=days)
    have = "; ".join(existing[:150]) or "nothing yet"
    parts = [
        f"Find real, current events and activities happening between {today} and {end} "
        "in the Washington DC region: DC; Northern Virginia (Arlington, Alexandria, Fairfax, "
        "Tysons, Reston, Chantilly, Manassas, Loudoun); Baltimore city and county; Howard "
        "County; Annapolis; Southern Maryland; and the Montgomery and Prince George's suburbs.",
        "The audience is two adults who have lived here for years and have seen every "
        "permanent Smithsonian exhibit, so prefer new exhibits, one-off events, comedy, "
        "theater, jazz, markets, festivals, sports, skating, holiday lights, outdoor "
        "activities, food and drink events, adult classes and perfume boutiques. No concerts "
        "except jazz. No kids or family programs.",
    ]
    if liked:
        parts.append("They liked: " + "; ".join(liked) + ".")
    if disliked:
        parts.append("They did not like: " + "; ".join(disliked) + ".")
    parts += [
        f"Skip anything already in this list: {have}.",
        f"Return up to {want} new picks. Each needs its own event or venue page URL that you "
        "found in search results; never invent a URL. Give the venue's coordinates as "
        "decimal latitude and longitude.",
        "End your reply with one JSON object and nothing after it, in this shape: "
        '{"events":[{"title":"","start":"YYYY-MM-DD","end":"YYYY-MM-DD","time":"HH:MM or empty",'
        '"days":"","place":"Venue, Town","area":"one of: ' + " | ".join(AREAS) + '",'
        '"kind":"one of: ' + " | ".join(KINDS) + '","url":"https://...","lat":0,"lng":0,'
        '"note":"one short sentence","price":""}]}',
    ]
    return "\n\n".join(parts)


def ask_anthropic(prompt, model):
    import anthropic  # pip install anthropic

    client = anthropic.Anthropic()  # ANTHROPIC_API_KEY or an `ant auth login` profile
    tools = [
        {"type": "web_search_20260318", "name": "web_search", "max_uses": 25},
        {"type": "web_fetch_20260318", "name": "web_fetch", "max_uses": 15},
    ]
    messages = [{"role": "user", "content": prompt}]
    container = None
    texts = []
    for _ in range(6):  # first request plus up to 5 resumes of a paused turn
        kwargs = dict(
            model=model,
            max_tokens=32000,
            output_config={"effort": "high"},
            betas=["server-side-fallback-2026-07-01"],
            fallbacks="default",
            tools=tools,
            messages=messages,
        )
        if container:
            kwargs["container"] = container
        with client.beta.messages.stream(**kwargs) as stream:
            msg = stream.get_final_message()
        if getattr(msg, "container", None):
            container = msg.container.id
        texts += [b.text for b in msg.content if b.type == "text"]
        if msg.stop_reason == "refusal":
            sys.exit("The model declined this request. Nothing was changed.")
        if msg.stop_reason != "pause_turn":
            if msg.stop_reason == "max_tokens":
                print("Warning: the reply hit max_tokens and may be cut short.", file=sys.stderr)
            return "\n".join(texts)
        messages.append({"role": "assistant", "content": msg.content})
    sys.exit("The search was still running after 5 resumes. Nothing was changed.")


def ask_openai(prompt, model):
    from openai import OpenAI  # pip install openai

    client = OpenAI()  # OPENAI_API_KEY
    resp = client.responses.create(model=model, tools=[{"type": "web_search"}], input=prompt)
    return resp.output_text


def extract_json(text):
    """Return the last JSON object in the text that has an "events" list."""
    for m in reversed(list(re.finditer(r"\{", text))):
        try:
            obj, _ = json.JSONDecoder().raw_decode(text[m.start():])
        except json.JSONDecodeError:
            continue
        if isinstance(obj, dict) and isinstance(obj.get("events"), list):
            return obj
    return None


def slug(title, start):
    base = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:40]
    return f"{base}-{start.replace('-', '')}"


def clean(e, today):
    """Check one pick from the model. Return a clean dict, or None to drop it."""
    date = re.compile(r"^\d{4}-\d\d-\d\d$")
    if not isinstance(e, dict) or not isinstance(e.get("title"), str) or not e["title"].strip():
        return None
    start, end = str(e.get("start", "")), str(e.get("end", "") or e.get("start", ""))
    url = str(e.get("url", ""))
    if not (date.match(start) and date.match(end) and url.startswith("https://")):
        return None
    try:
        lat, lng = float(e.get("lat")), float(e.get("lng"))
    except (TypeError, ValueError):
        return None
    if not (LAT_MIN < lat < LAT_MAX and LNG_MIN < lng < LNG_MAX):
        return None
    if end < start:
        end = start
    if end < today.isoformat():
        return None
    time = str(e.get("time", ""))
    return {
        "title": e["title"].strip()[:80],
        "start": start,
        "end": end,
        "time": time if re.match(r"^\d\d:\d\d$", time) else "",
        "days": str(e.get("days", ""))[:40],
        "place": str(e.get("place", ""))[:80],
        "area": e.get("area") if e.get("area") in AREAS else "DC",
        "kind": e.get("kind") if e.get("kind") in KINDS else "Festival",
        "url": url,
        "lat": round(lat, 5),
        "lng": round(lng, 5),
        "note": str(e.get("note", ""))[:200],
        "price": str(e.get("price", ""))[:30],
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--provider", default=os.environ.get("AROUND_DC_PROVIDER", "anthropic"),
                    choices=["anthropic", "openai"])
    ap.add_argument("--model", default=os.environ.get("AROUND_DC_MODEL"))
    ap.add_argument("--days", type=int, default=14, help="how far ahead to look (default 14)")
    ap.add_argument("--max-new", type=int, default=20, help="most picks to ask for (default 20)")
    ap.add_argument("--replace", action="store_true",
                    help="keep only the new picks instead of merging with current ones")
    ap.add_argument("--marks", help="optional JSON of stars and thumbs exported from the app, to steer picks")
    ap.add_argument("--from-file", help="parse a saved model reply instead of calling a model")
    ap.add_argument("--dry-run", action="store_true", help="print the prompt and stop")
    ap.add_argument("--events", default=str(EVENTS), help="path to events.json")
    args = ap.parse_args()

    today = dt.date.today()
    path = Path(args.events)
    data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    current = [e for e in data.get("events", []) if e.get("end", "") >= today.isoformat()]

    liked, disliked = [], []
    if args.marks:
        marks = json.loads(Path(args.marks).read_text(encoding="utf-8"))
        for m in marks.values() if isinstance(marks, dict) else []:
            label = f"{m.get('title', '')} ({m.get('kind', '')})"
            if m.get("vote") == -1:
                disliked.append(label)
            elif m.get("vote") == 1 or m.get("star"):
                liked.append(label)

    prompt = build_prompt(today, args.days, [e["title"] for e in current],
                          liked[:15], disliked[:15], args.max_new)
    if args.dry_run:
        print(prompt)
        return

    if args.from_file:
        reply = Path(args.from_file).read_text(encoding="utf-8")
    else:
        model = args.model or DEFAULT_MODELS.get(args.provider)
        if not model:
            sys.exit(f"Set --model (or AROUND_DC_MODEL) for the {args.provider} provider.")
        print(f"Asking {args.provider} ({model}) for new picks. This can take a few minutes.",
              file=sys.stderr)
        reply = ask_anthropic(prompt, model) if args.provider == "anthropic" else ask_openai(prompt, model)

    found = extract_json(reply)
    if not found:
        sys.exit("No JSON with an events list was found in the reply. Nothing was changed.")

    kept = [] if args.replace else list(current)
    seen = {(e["title"] + e["start"]).lower() for e in kept}
    ids = {e.get("id") for e in kept}
    added = dropped = 0
    for raw in found["events"]:
        e = clean(raw, today)
        if not e or (e["title"] + e["start"]).lower() in seen:
            dropped += 1
            continue
        base = slug(e["title"], e["start"])
        e["id"], n = base, 2
        while e["id"] in ids:
            e["id"], n = f"{base}-{n}", n + 1
        ids.add(e["id"])
        seen.add((e["title"] + e["start"]).lower())
        kept.append(e)
        added += 1

    if not kept:
        sys.exit("No usable picks came back. Nothing was changed.")
    kept.sort(key=lambda e: (e["start"], e.get("time") or "99"))
    data["updated"] = today.isoformat()
    data["events"] = kept
    path.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"Added {added} new picks, skipped {dropped}. events.json now has {len(kept)} picks.")


if __name__ == "__main__":
    main()
