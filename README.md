# Around DC

Simple app to navigate what's happening around DC to help with ideation and planning.

**Live demo:** _coming soon (GitHub Pages link goes here)_

<p align="center">
  <img src="screenshots/home.jpg" alt="Home screen with the cherry blossom header, search, kind tiles and a featured pick" width="260">
  <img src="screenshots/map.jpg" alt="Map of DC with pins for picks and the starting point" width="260">
  <img src="screenshots/plan.jpg" alt="Weekend plan with a saved pick and restaurants nearby" width="260">
</p>

Around DC is a mobile-first web app for planning weekends in the DC region: Washington, Baltimore, Northern Virginia, Annapolis and Southern Maryland. It gathers things to do (jazz, comedy, theater, markets, exhibits, sports, hikes, holiday lights, ice rinks, perfume shops and more), shows food and drink spots near each one, puts everything on a map with distances, and lets you build a weekend plan.

It's a static site: one HTML file and a few JSON data files, with no build step, no framework and no server code.

## Features

- **Browse picks:** search, filter by kind, area and weekend, with a featured pick and "Recommended for you" and "Close to" rails.
- **Distances:** choose a starting point (Union Station, Capitol Hill, Arlington, Baltimore and others) and every pick shows how far away it is.
- **Food nearby:** each pick lists restaurants and bars within a few miles, drawn from local food guides and Yelp.
- **Map:** a road map of the region drawn in SVG from Natural Earth data, with pins, pinch and wheel zoom, and an "Open in Google Maps" link for the selected spot.
- **Plan:** star picks to build a weekend plan, and rate picks up or down. "Recommended for you" learns from your ratings, and a thumbs down hides a pick.
- **Saved in your browser:** stars, ratings and your plan are kept in the browser's local storage, so they stay on your device with no account.
- Swipe left and right, or use the bottom bar, to move between Home, Map and Plan. Light and dark mode follow your device.

## Data

The picks are a snapshot. `events.json` holds 116 picks gathered on December 31, 2026, so most dated events fall around the turn of the year, while longer exhibits run further. Each pick links to its own event or venue page, so check that page for the latest times and prices before going. Some coordinates are estimated from street addresses.

## Run it locally

The page loads its data with `fetch`, so it needs to be served over http rather than opened straight from disk:

```
python3 -m http.server 8000
```

Then open http://localhost:8000 in a browser. Any static host works the same way, including GitHub Pages.

## Files

| File | What it holds |
| --- | --- |
| `index.html` | The whole app: layout, styles and code. |
| `events.json` | The weekend picks: title, kind, area, place, dates, times, coordinates and link. |
| `food.json` | About 300 restaurants and bars grouped around hubs across the region, with cuisine, price, a short reason and link. |
| `shops.json` | Perfume shops and boutiques shown as year-round picks. |
| `basemap.json` | Map data: roads, water, urban areas and town labels, built from Natural Earth. |
| `hero.jpg` | The header photo (cherry blossoms and the Jefferson Memorial). |
| `screenshots/` | Phone screenshots of the home screen, map and plan, shown above. |
| `scripts/build.py` | Merges the raw pick lists into `events.json` and adds ids to `food.json`. |
| `scripts/raw/` | The raw pick lists for DC, Northern Virginia and Maryland, and the raw food list. |
| `scripts/map/` | Scripts used to build `basemap.json`, the header and parts of the interface, plus the map drawing code. |

The build scripts were written for the workspace they first ran in, so adjust their file paths before running them here.

## How it was built

I built Around DC with Claude, Anthropic's AI assistant. I set the goals and made the product decisions: what to include, the audience, the areas to cover, the look and the features. Claude wrote the code, researched the events and food spots on the web, and built the map data. It started as an app that ran inside Claude and was then turned into this standalone web app.

## Credits

- Map data: [Natural Earth](https://www.naturalearthdata.com/) (public domain).
- Font: [Public Sans](https://public-sans.digital.gov/) via Google Fonts.
- Header photo: my own.
