# Around DC

Simple app to navigate what's happening around DC to help with ideation and planning.

[![Tests](https://github.com/rock-frog/around-dc/actions/workflows/tests.yml/badge.svg)](https://github.com/rock-frog/around-dc/actions/workflows/tests.yml)

### [Try the live demo](https://rock-frog.github.io/around-dc/)

Open it on your phone and add it to your home screen to use it like an app.

<p align="center">
  <img src="assets/screenshots/home.jpg" alt="Home screen with the cherry blossom header, search, kind tiles and a featured pick" width="260">
  <img src="assets/screenshots/map.jpg" alt="Map of DC with pins for picks and the starting point" width="260">
  <img src="assets/screenshots/plan.jpg" alt="Weekend plan with a saved pick and restaurants nearby" width="260">
</p>

Around DC is a mobile-first web app for planning weekends in the DC region: Washington, Baltimore, Northern Virginia, Annapolis and Southern Maryland. It gathers things to do (jazz, comedy, theater, markets, exhibits, sports, hikes, holiday lights, ice rinks, perfume shops and more), shows food and drink spots near each one, puts everything on a map with distances, and lets you build a weekend plan.

It's a static site: one HTML file and a few JSON data files, with no build step, no framework and no server code. It installs on a phone like an app and works offline.

## Features

- **Browse picks:** search, filter by kind, area and weekend, with a featured pick and "Recommended for you" and "Close to" rails.
- **Distances:** choose a starting point (Union Station, Capitol Hill, Arlington, Baltimore and others) and every pick shows how far away it is.
- **Food nearby:** each pick lists restaurants and bars within a few miles, drawn from local food guides and Yelp, plus your own Google Maps saves if you import them.
- **Map:** a road map of the region drawn in SVG from Natural Earth data, with pins, pinch and wheel zoom, and an "Open in Google Maps" link for the selected spot.
- **Plan:** star picks to build a weekend plan, and rate picks up or down. "Recommended for you" learns from your ratings, and a thumbs down hides a pick.
- **Private by design:** stars, ratings and your plan stay in your browser's local storage, with no account and no server.
- **Installable and offline:** add it to your home screen from the browser menu. It opens offline with the last picks it loaded.
- Swipe left and right, or use the bottom bar, to move between Home, Map and Plan. Light and dark mode follow your device.

## How it works

```mermaid
flowchart LR
  AI["AI model with web search<br/>(Claude by default)"] -->|scripts/find_picks.py| EV[data/events.json]
  TK["Google Takeout<br/>saved lists (CSV)"] -->|scripts/import_saves.py| SV["data/saved.json<br/>(stays on your machine)"]
  FD[data/food.json] --> APP
  SH[data/shops.json] --> APP
  BM[data/basemap.json] --> APP
  EV --> APP["index.html<br/>(the whole app)"]
  SV -.optional.-> APP
  APP <--> LS[("Browser storage<br/>stars, ratings, plan")]
  SW[sw.js] -.offline cache.-> APP
```

A few choices and why:

- **Static JSON instead of a backend.** The data changes a couple of times a week, so a script rewrites a file and the page reads it. Anything that serves files can host it, and there's nothing to keep running.
- **A map drawn from bundled data.** Tile servers need keys, have usage limits and fail offline. The road map is a 140 KB file built from Natural Earth and drawn as SVG, so it loads instantly and works with no connection. The trade-off is less street detail, which "Open in Google Maps" covers.
- **Local storage for the plan.** Saving picks needs no sign-in and no database, and nobody else can see your plan. The trade-off is that it doesn't sync between devices.
- **The AI only suggests, the script decides.** The model returns picks as JSON, and the script keeps only picks with valid dates, an https link, a known kind and area, and coordinates inside the region. Anything else is dropped before it reaches the app.
- **One file for the app.** `index.html` holds the layout, styles and code, with no build tools. It's easy to read, host and change.

## Run it locally

The page loads its data with `fetch`, so serve the folder over http rather than opening the file from disk:

```
python3 -m http.server 8000
```

Then open http://localhost:8000. Any static host works the same way, including GitHub Pages.

## Install it on your phone

Open the site in your phone's browser. In Chrome on Android, tap the menu and then **Install app** (or **Add to Home screen**). In Safari on iPhone, tap **Share** and then **Add to Home Screen**. Installing needs the site served over https, which GitHub Pages does.

## Find new picks

`scripts/find_picks.py` asks an AI model to search the web for events over the next two weeks and merges new picks into `data/events.json`. It uses Claude (`claude-opus-5-6`) through the Anthropic API by default, and OpenAI as a setting. Every pick is checked before it is kept, and the file is left alone if nothing usable comes back.

**Set up Claude (default):**

```
pip install anthropic
ant auth login   # or set ANTHROPIC_API_KEY, ant CLI: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart
python3 scripts/find_picks.py --dry-run   # shows the prompt, calls nothing
python3 scripts/find_picks.py
```

The script turns on Anthropic's server-side fallback, so if the model declines a request, the API retries it on another Claude model. Claude Opus 5.6 needs an account with standard (30-day) data retention; on a zero data retention account, pass `--model claude-opus-5-5`.

**Use OpenAI instead:**

```
pip install openai
export OPENAI_API_KEY=...
python3 scripts/find_picks.py --provider openai --model <model name>
```

**Other options:** `--replace` keeps only freshly found picks, `--days 21` looks further ahead, `--max-new 30` asks for more, and `--from-file reply.txt` parses a saved model reply without calling anything. `--marks marks.json` steers picks with your ratings: in the browser console on the app, run `copy(localStorage.getItem('aroundDC.marks'))` and paste the result into a file.

**Cost:** each run is billed to your API account. It makes up to 25 web searches and 15 page fetches plus model tokens, and a run usually takes a few minutes. Check your provider's pricing page before scheduling it.

**Run it on GitHub:** the workflow in `.github/workflows/find-picks.yml` runs the script and commits the new picks.

1. In the repository's **Settings > Secrets and variables > Actions**, add a secret named `ANTHROPIC_API_KEY` (or `OPENAI_API_KEY`). The key lives only in GitHub's secrets, never in the code or the page.
2. Open the **Actions** tab, choose **Find new picks** and press **Run workflow**.
3. To run it every Wednesday and Thursday, remove the `#` in front of the two `schedule` lines in the workflow file. It stays manual until you do.

## Import your Google Maps saves

`scripts/import_saves.py` turns your saved lists from Google Maps into `data/saved.json`, and the app then shows your nearby saves under each pick when you run it locally. That file and the `saves/` folder are in `.gitignore`, and the hosted site never asks for it, so your places never go online.

1. Go to [Google Takeout](https://takeout.google.com), press **Deselect all**, tick **Saved**, and export. Download the zip when it's ready.
2. Unzip it and copy the CSV files from its `Saved` folder (one per list, such as `Want to go.csv`) into a `saves/` folder in this repository.
3. Run the script. Most Takeout links don't include coordinates, so pick a geocoder to look up each place:

```
python3 scripts/import_saves.py saves/ --geocoder nominatim --contact you@example.com
# or, with a Google Maps Platform key that has the Geocoding API turned on:
GOOGLE_MAPS_API_KEY=... python3 scripts/import_saves.py saves/ --geocoder google
```

Nominatim is OpenStreetMap's free search. It allows one lookup a second and asks for contact details, so a few hundred places take a few minutes. Lookups are cached in `saves/geocode-cache.json`, so a rerun only looks up new places. The script lists any place it couldn't find; pin those by hand with `--overrides pins.csv` (columns `name,lat,lng`). Places outside the DC region are left out.

To try it without your own data: `python3 scripts/import_saves.py scripts/examples/ --overrides scripts/examples/overrides.example.csv`. The sample rows are made up.

## Tests

```
python3 -m unittest discover -s tests -v
```

The tests check that every data file parses and has the fields the app needs, that the page runs without any outside platform, that the install files exist, and that both scripts handle the sample inputs correctly. GitHub runs them on every push.

## Project layout

| Path | What it holds |
| --- | --- |
| `index.html` | The whole app: layout, styles and code. |
| `manifest.webmanifest`, `sw.js` | Install settings and the offline cache. |
| `data/events.json` | The weekend picks: title, kind, area, place, dates, times, coordinates and link. |
| `data/food.json` | About 300 restaurants and bars around the region, with cuisine, price, a short reason and link. |
| `data/shops.json` | Perfume shops and boutiques shown as year-round picks. |
| `data/basemap.json` | Map data: roads, water, urban areas and town labels, built from Natural Earth. |
| `assets/` | The header photo, app icons and README screenshots. |
| `scripts/find_picks.py` | Finds new picks with an AI model. |
| `scripts/import_saves.py` | Imports Google Maps saved lists. |
| `scripts/examples/` | Made-up sample inputs for both scripts. |
| `scripts/build.py`, `scripts/raw/`, `scripts/map/` | The scripts and raw lists used to build the first data files and the map. They were written for the workspace they first ran in, so adjust their paths before rerunning them. |
| `tests/` | Automated tests. |
| `.github/workflows/` | The test run on every push, and the optional picks run. |

## Data

The picks in this repository were gathered on December 31, 2026, so most dated events fall around the turn of the year, while longer exhibits run further. Run `scripts/find_picks.py` to bring them up to date. Each pick links to its own event or venue page, so check that page for the latest times and prices before going. Some coordinates are estimated from street addresses.

## How it was built

I built Around DC with Claude, Anthropic's AI assistant. I set the goals and made the product decisions: what to include, the audience, the areas to cover, the look and the features. Claude wrote the code, researched the events and food spots on the web, and built the map data. It started as an app that ran inside Claude and was then turned into this standalone web app.

## Credits

- Map data: [Natural Earth](https://www.naturalearthdata.com/) (public domain).
- Font: [Public Sans](https://public-sans.digital.gov/) via Google Fonts.
- Header photo: my own.

## License

The code is under the [MIT License](LICENSE). The header photo and app icons are not covered by it.
