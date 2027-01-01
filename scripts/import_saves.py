#!/usr/bin/env python3
"""Turn Google Maps saved lists (from Google Takeout) into saved.json for Around DC.

Takeout gives one CSV per saved list, with the columns Title, Note, URL, Tags, Comment.
This script reads every CSV in a folder, finds each place's coordinates, keeps the
ones inside the DC region, and writes data/saved.json. The app then
shows nearby saves under each pick ("From your Google Maps lists").

Coordinates come from, in this order:
  1. a manual overrides file (--overrides, CSV with name,lat,lng)
  2. the Maps link itself, when it carries them (@lat,lng or !3d..!4d..)
  3. a geocoder, if you choose one:
       --geocoder nominatim   free OpenStreetMap search, one lookup a second.
                              Its usage policy asks for contact details:
                              pass --contact with your email or website.
       --geocoder google      Google Geocoding API, set GOOGLE_MAPS_API_KEY.
Lookups are cached in saves/geocode-cache.json so a rerun doesn't repeat them.

data/saved.json and the saves/ folder are in .gitignore, so your own places stay
out of the repository.

Examples:
  python3 scripts/import_saves.py saves/                          # links and overrides only
  python3 scripts/import_saves.py saves/ --geocoder nominatim --contact you@example.com
  python3 scripts/import_saves.py scripts/examples/               # try it on the sample list
"""

import argparse
import csv
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LAT_MIN, LAT_MAX, LNG_MIN, LNG_MAX = 37.8, 39.8, -78.2, -75.9
REGION_HINT = "Washington DC area"


def coords_from_url(url):
    m = re.search(r"!3d(-?\d+\.\d+)!4d(-?\d+\.\d+)", url) or re.search(r"@(-?\d+\.\d+),(-?\d+\.\d+)", url)
    if m:
        return float(m.group(1)), float(m.group(2))
    return None


def in_region(lat, lng):
    return LAT_MIN < lat < LAT_MAX and LNG_MIN < lng < LNG_MAX


def get_json(url, headers):
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode("utf-8"))


def geocode_nominatim(name, contact):
    q = urllib.parse.urlencode({
        "q": name, "format": "jsonv2", "limit": 1, "bounded": 1,
        "viewbox": f"{LNG_MIN},{LAT_MAX},{LNG_MAX},{LAT_MIN}",
    })
    res = get_json(f"https://nominatim.openstreetmap.org/search?{q}",
                   {"User-Agent": f"around-dc-import/1.0 ({contact})"})
    time.sleep(1.1)  # Nominatim allows one request a second
    if res:
        return float(res[0]["lat"]), float(res[0]["lon"])
    return None


def geocode_google(name, key):
    q = urllib.parse.urlencode({
        "address": f"{name}, {REGION_HINT}",
        "bounds": f"{LAT_MIN},{LNG_MIN}|{LAT_MAX},{LNG_MAX}",
        "key": key,
    })
    res = get_json(f"https://maps.googleapis.com/maps/api/geocode/json?{q}", {})
    if res.get("status") == "OK" and res.get("results"):
        loc = res["results"][0]["geometry"]["location"]
        return float(loc["lat"]), float(loc["lng"])
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder", help="folder with the Takeout CSV files")
    ap.add_argument("--out", default=str(ROOT / "data" / "saved.json"))
    ap.add_argument("--overrides", help="CSV with name,lat,lng for places to pin by hand")
    ap.add_argument("--geocoder", choices=["nominatim", "google"])
    ap.add_argument("--contact", help="your email or website, required by Nominatim's usage policy")
    ap.add_argument("--cache", default=str(ROOT / "saves" / "geocode-cache.json"))
    args = ap.parse_args()

    if args.geocoder == "nominatim" and not args.contact:
        sys.exit("Nominatim asks every app to identify itself: add --contact with your email or website.")
    gkey = os.environ.get("GOOGLE_MAPS_API_KEY", "")
    if args.geocoder == "google" and not gkey:
        sys.exit("Set GOOGLE_MAPS_API_KEY to use the Google geocoder.")

    overrides = {}
    if args.overrides:
        for r in csv.DictReader(open(args.overrides, encoding="utf-8-sig")):
            overrides[r["name"].strip().lower()] = (float(r["lat"]), float(r["lng"]))

    cache_path = Path(args.cache)
    cache = json.loads(cache_path.read_text(encoding="utf-8")) if cache_path.exists() else {}

    places = {}  # one entry per place, with every list it appears in
    files = sorted(Path(args.folder).glob("*.csv"))
    if not files:
        sys.exit(f"No CSV files in {args.folder}.")
    for f in files:
        list_name = f.stem.replace(".example", "")
        for r in csv.DictReader(open(f, encoding="utf-8-sig")):
            name = (r.get("Title") or "").strip()
            if not name:
                continue
            url = (r.get("URL") or "").strip()
            key = (name.lower(), url)
            p = places.setdefault(key, {"name": name, "url": url, "lists": [], "note": (r.get("Note") or "").strip()})
            if list_name not in p["lists"]:
                p["lists"].append(list_name)

    out, missing, outside = [], [], 0
    for p in places.values():
        name, url = p["name"], p["url"]
        ll = overrides.get(name.lower()) or coords_from_url(url)
        if not ll and args.geocoder:
            ck = f"{args.geocoder}:{name}"
            if ck not in cache:
                try:
                    cache[ck] = (geocode_nominatim(name, args.contact) if args.geocoder == "nominatim"
                                 else geocode_google(name, gkey))
                except Exception as err:  # network trouble: skip this one, keep going
                    print(f"Lookup failed for {name}: {err}", file=sys.stderr)
                    cache[ck] = None
            ll = tuple(cache[ck]) if cache[ck] else None
        if not ll:
            missing.append(name)
            continue
        lat, lng = ll
        if not in_region(lat, lng):
            outside += 1
            continue
        out.append({
            "name": name,
            "lat": round(lat, 5),
            "lng": round(lng, 5),
            "url": url if url.startswith("https://www.google.com/maps/") else "",
            "list": ", ".join(p["lists"]),
            "cuisine": "",
            "note": p["note"][:120],
        })

    if args.geocoder:
        cache_path.parent.mkdir(parents=True, exist_ok=True)
        cache_path.write_text(json.dumps(cache, ensure_ascii=False, indent=0), encoding="utf-8")
    Path(args.out).write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"Wrote {len(out)} places to {args.out}. {outside} were outside the DC region.")
    if missing:
        print(f"{len(missing)} had no coordinates. Add them to an overrides file or use a geocoder:")
        for n in missing[:25]:
            print("  " + n)
        if len(missing) > 25:
            print(f"  ...and {len(missing) - 25} more")


if __name__ == "__main__":
    main()
