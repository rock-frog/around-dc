# Around DC

Simple app to navigate what's happening around DC to help with ideation and planning.

A one-page web app for planning weekends around Washington, DC, Baltimore, Northern Virginia, Annapolis and Southern Maryland. It lists things to do (shows, comedy, jazz, markets, exhibits, sports, hikes, holiday lights, ice rinks, perfume shops and more), with food and drink spots near each pick, a map with distances, and a weekend plan.

<p align="center">
  <img src="screenshots/home.jpg" alt="Home screen with the cherry blossom header, search, kind tiles and a featured pick" width="260">
  <img src="screenshots/map.jpg" alt="Map of DC with pins for picks and the starting point" width="260">
  <img src="screenshots/plan.jpg" alt="Weekend plan with a saved pick and restaurants nearby" width="260">
</p>

This repository is a snapshot. The live app runs as a Claude artifact, and its picks are refreshed twice a week (Wednesday and Thursday mornings) by a scheduled Claude task that rewrites `events.json`. The copy here only changes when someone commits a newer `events.json`.

## What it does

- **Home:** search, kind tiles, date chips, a featured pick, "Recommended for you" and "Close to" rails, and the full list of picks.
- **Distances from:** pick a starting point (Union Station by default, or another neighborhood) and every pick shows how far away it is.
- **Food nearby:** each pick lists restaurants and bars close to it, drawn from curated local lists and a few Yelp finds.
- **Map:** a drawn road map of the region (no outside map tiles) with pins, zoom and an "Open in Google Maps" link for the selected spot.
- **Plan:** star picks to build a weekend plan, and rate picks up or down.
- Swipe left and right, or use the bottom bar, to move between Home, Map and Plan.

## How to open it

The page loads its data files with `fetch`, so it needs to be served over http rather than opened straight from disk. From this folder:

```
python3 -m http.server 8000
```

Then open http://localhost:8000 in a browser.

Saving picks to the plan, thumbs up or down, and the "Find new picks" button use storage and AI features that only exist inside Claude. Opened anywhere else, the app shows every pick, the food, the map and distances, and says that saving isn't available in that view.

GitHub Pages could host it later, but it is not turned on.

## Files

| File | What it holds |
| --- | --- |
| `index.html` | The whole app: layout, styles and code. |
| `events.json` | The weekend picks: title, kind, area, place, dates, times, coordinates and link. Rewritten by the scheduled refresh. |
| `food.json` | About 300 restaurants and bars grouped around hubs across the region, with cuisine, price, a short reason and link. |
| `shops.json` | Perfume shops and boutiques shown as year-round picks. |
| `basemap.json` | Map data: roads, water, urban areas and town labels, built from Natural Earth. |
| `hero.jpg` | The header photo (cherry blossoms and the Jefferson Memorial). |
| `screenshots/` | Phone screenshots of the home screen, map and plan, shown above. |
| `scripts/build.py` | Merges the raw pick lists into `events.json` and adds ids to `food.json`. |
| `scripts/raw/` | The raw pick lists for DC, Northern Virginia and Maryland, and the raw food list. |
| `scripts/map/` | Scripts used to build `basemap.json`, the header and parts of the interface, plus the map drawing code. |

The build scripts were written for the workspace they ran in, so their file paths point there. Adjust the paths before running them here.

## Notes

- Personal saved places are not part of this repository. The app looks for an optional `saved.json`; when it is missing, the food lists show only the curated spots.
- Some coordinates are estimated from street addresses.
- Event details change. Check each event's own link before going.
