"""Checks for Around DC's data files, page and scripts. Run: python3 -m unittest discover tests"""

import datetime as dt
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import find_picks  # noqa: E402

KINDS = set(find_picks.KINDS)
AREAS = set(find_picks.AREAS)
DATE = re.compile(r"^\d{4}-\d\d-\d\d$")


def load(name):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


def in_region(lat, lng):
    return 37.8 < lat < 39.8 and -78.2 < lng < -75.9


class DataFiles(unittest.TestCase):
    def test_events(self):
        data = load("events.json")
        self.assertTrue(DATE.match(data["updated"]))
        events = data["events"]
        self.assertGreater(len(events), 0)
        ids = set()
        for e in events:
            with self.subTest(e.get("id")):
                for key in ("id", "title", "start", "end", "place", "area", "kind", "url", "lat", "lng"):
                    self.assertIn(key, e)
                self.assertTrue(DATE.match(e["start"]) and DATE.match(e["end"]))
                self.assertLessEqual(e["start"], e["end"])
                self.assertIn(e["kind"], KINDS)
                self.assertIn(e["area"], AREAS)
                self.assertTrue(e["url"].startswith(("https://", "http://")))
                self.assertTrue(in_region(e["lat"], e["lng"]))
                self.assertNotIn(e["id"], ids)
                ids.add(e["id"])

    def test_food(self):
        food = load("food.json")
        self.assertGreater(len(food), 0)
        for f in food:
            with self.subTest(f.get("name")):
                for key in ("name", "lat", "lng", "url"):
                    self.assertIn(key, f)
                self.assertTrue(in_region(f["lat"], f["lng"]))

    def test_shops(self):
        for s in load("shops.json")["shops"]:
            with self.subTest(s.get("title")):
                self.assertEqual(s["kind"], "Perfume")
                self.assertTrue(in_region(s["lat"], s["lng"]))

    def test_basemap_parses(self):
        self.assertIsInstance(load("basemap.json"), dict)

    def test_no_personal_saves_committed(self):
        tracked = subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True).stdout.split()
        self.assertNotIn("data/saved.json", tracked)


class Page(unittest.TestCase):
    def setUp(self):
        self.html = (ROOT / "index.html").read_text(encoding="utf-8")

    def test_runs_without_claude(self):
        self.assertNotIn("window.claude", self.html)

    def test_files_it_loads_exist(self):
        for path in re.findall(r"fetch\('([^']+)'\)", self.html):
            if path != "data/saved.json":  # optional, made by import_saves.py
                self.assertTrue((ROOT / path).exists(), path)

    def test_install_files(self):
        manifest = json.loads((ROOT / "manifest.webmanifest").read_text(encoding="utf-8"))
        for icon in manifest["icons"]:
            self.assertTrue((ROOT / icon["src"]).exists(), icon["src"])
        self.assertTrue((ROOT / "sw.js").exists())
        for path in re.findall(r"'([^']+\.[a-z]+)'", (ROOT / "sw.js").read_text(encoding="utf-8")):
            self.assertTrue((ROOT / path).exists(), path)


class FindPicks(unittest.TestCase):
    def test_sample_reply(self):
        reply = (ROOT / "scripts" / "examples" / "sample-reply.txt").read_text(encoding="utf-8")
        found = find_picks.extract_json(reply)
        self.assertEqual(len(found["events"]), 4)
        today = dt.date(2099, 1, 1)
        kept = [e for e in (find_picks.clean(x, today) for x in found["events"]) if e]
        self.assertEqual([e["title"] for e in kept], ["Example Jazz Night", "Example Winter Market"])

    def test_merges_into_events_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "events.json"
            path.write_text(json.dumps({"updated": "2099-01-01", "events": []}))
            subprocess.run([sys.executable, str(ROOT / "scripts" / "find_picks.py"), "--events", str(path),
                            "--from-file", str(ROOT / "scripts" / "examples" / "sample-reply.txt")],
                           check=True, capture_output=True)
            events = json.loads(path.read_text())["events"]
            self.assertEqual(len(events), 2)
            self.assertTrue(all(e["id"] for e in events))

    def test_drops_bad_picks(self):
        today = dt.date(2099, 1, 1)
        good = {"title": "T", "start": "2099-01-02", "end": "2099-01-02", "url": "https://x.org",
                "lat": 38.9, "lng": -77.0, "area": "DC", "kind": "Jazz"}
        self.assertIsNotNone(find_picks.clean(good, today))
        for bad in ({"url": "javascript:alert(1)"}, {"lat": 40.7, "lng": -74.0},
                    {"start": "tomorrow"}, {"end": "2098-12-31", "start": "2098-12-30"}):
            self.assertIsNone(find_picks.clean({**good, **bad}, today))


class ImportSaves(unittest.TestCase):
    def test_sample_lists(self):
        ex = ROOT / "scripts" / "examples"
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "saved.json"
            subprocess.run([sys.executable, str(ROOT / "scripts" / "import_saves.py"), str(ex),
                            "--overrides", str(ex / "overrides.example.csv"), "--out", str(out)],
                           check=True, capture_output=True)
            saved = json.loads(out.read_text())
            self.assertEqual(sorted(p["name"] for p in saved),
                             ["Example Corner Bakery", "Example Harbor Cafe", "Example Noodle Bar"])
            for p in saved:
                self.assertTrue(in_region(p["lat"], p["lng"]))
                self.assertEqual(p["list"], "Want to go")


if __name__ == "__main__":
    unittest.main()
