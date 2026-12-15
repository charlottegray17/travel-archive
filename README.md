<a href="https://shesupandaway.com/the-travel-archive/"><img src="docs/images/stat-stamps.png" alt="Travel Archive: 68 trips and extended stays, 33 countries abroad, 968 days abroad, 179 cities and places, 2016 to 2026" width="100%"></a>

# Travel Archive

**I rebuilt ten years of my travel history from photo metadata and turned it into a living, formula-driven dashboard and a blog feature.**

📮 [Read the full story on my blog →](https://shesupandaway.com/the-travel-archive/)

<img src="docs/images/photo-strip.png" alt="Polaroids from Saint Lucia, New York, Playa del Carmen, the Gold Coast and Brisbane" width="100%">

<img src="docs/images/travel-wrapped.gif" alt="The Travel Wrapped dashboard switching between all time, 2016, 2019, 2022 and 2025" width="100%">

---

## The brief

I had about 119,000 photos and videos, and no record of where I'd actually been. My photos already carry a date and, most of the time, a location. So the question was simple: could I rebuild where I was, day by day, from 2016 to 2026, without scrolling through every photo?

It's a memory project first. I wanted to remember the life I've lived and turn trips into posts for my travel blog, *She's Up And Away*. The dates are a good guide, not a passport stamp.

## My role

I designed the project, set the rules, answered the questions the data couldn't, and checked every result against my own memory. I built it with Claude, which wrote the code and formulas to my brief. That's the same credit I use on my blog: designed and directed by me, put together with Claude.

## How it works

<img src="docs/images/pipeline.png" alt="Pipeline: Apple Photos library, osxphotos and Python, trip-building rules, Google Sheets dashboard, blog and map" width="100%">

1. **Read the metadata, not the pictures.** [osxphotos](https://github.com/RhetTbull/osxphotos) reads the Photos library on my Mac read-only and writes one file of dates and places per year. No photo was moved, edited or uploaded.
2. **Build trips.** Python groups photos taken away from home into trips and applies the rules below.
3. **Ask, don't guess.** Anything unclear becomes a question for me. My answers go back into the trip notes.
4. **Pilot first.** I ran 2019 on its own, fixed the rules, then ran every year from 2016 in one go.
5. **Share it.** A Google Sheet holds the data and a "Travel Wrapped" dashboard, which feeds my blog post and a world map.

### The rules (the bit that took judgement)

- **Home moves.** London is home by default, but I lived in Maastricht (2016 to 2018) and Barbados (part of 2021). A trip is measured from wherever home was at the time, so London counted as a trip during my Maastricht years.
- **Away means more than 20 km** from the home base at the time.
- **No photos never means "at home".** Gaps of three days or fewer between home photos count as home. Longer gaps are marked **Unknown**.
- **One journey, one trip.** A multi-city trip is one trip, and each day is counted once.
- **Extended stays.** Anything 28 days or longer is an extended stay, not a trip. It still counts towards days abroad.
- **What counts as a country.** At least five located photos. Territories count (Aruba, Guadeloupe). A few plane-window photos over Algeria don't, and neither does Martinique, where I never went ashore.
- **Confidence levels.** Every trip and timeline row is rated High, Medium or Low, with a note saying why.
- **No invented memories.** Blog ideas are built only from places and dates. The stories stay mine.

### The spreadsheet

Nine tabs, all formula-driven. A dropdown on the dashboard switches between "All time" and any single year, and every tile, list and chart updates with it.

<img src="docs/images/travel-statistics.png" alt="Charts: trips per year, days travelling per year, days at home, travelling and unknown, and countries abroad per year" width="100%">

<img src="docs/images/trip-database.png" alt="The Trip Database, one row per trip with countries, duration, trip type, photo count, confidence and blog status" width="100%">

<sub>Private columns (cities, exact dates, notes and albums) are hidden in this screenshot.</sub>

Every tab and column is listed in [sheet/schema.md](sheet/schema.md), and the formulas I'm proudest of are explained in [sheet/formulas.md](sheet/formulas.md).

## Bugs fixed

**The country count that kept changing.** My first count said 29 countries. Then I found the sheet only read the first three countries of each trip, so long multi-country trips were being cut short. Widening it to seven slots took the count to 35. Taking out territories and a flyover brought it to 31. Then I checked it against my own hand-kept A to Z list: Aruba and Guadeloupe went back in, and Malta and Spain, which my photos had missed, went on. Final answer: 33 abroad, 34 with the UK.

**Flight days.** Trip dates come from the first and last photo away from home, so a travel day can be out by one. Rather than guess, I keep the dates editable and label them as estimates.

## Lessons learned

- **Definitions are decisions.** Does a territory count? A layover? A cruise stop where nobody got off? The data can't answer that. I had to, and then write it down.
- **Check the numbers against real life.** The Questions tab was where my memory corrected the photos, and the photos corrected my memory.
- **Pilot on one year.** Doing 2019 alone first caught most of the rule problems before they spread across ten years.
- **Privacy by design.** The public version of this project has no GPS, no exact dates and no names. See below.

## Run it on your own photos

You'll need a Mac with Apple Photos.

```bash
brew install pipx && pipx install osxphotos
osxphotos run scripts/year_counts.py           # how many photos per year, and how many have a location
osxphotos run scripts/export_all_years.py      # one CSV per year, GPS off by default
```

Options for the export:

| Option | What it does |
|---|---|
| `--gps round` | include coordinates rounded to 1 decimal place (about 11 km) |
| `--home LAT,LON --home-radius-km 20` | leave out every photo taken near home |
| `--zip` | bundle the CSVs into one zip |

Your exported files land in `photos_metadata/`, which git ignores, so they can't be committed by accident.

## What's in this repo

```
scripts/      the two osxphotos scripts
sheet/        the spreadsheet's structure and formulas, explained
data/sample/  my 68 trips at country and month level (no cities, dates or notes)
web/          the blog post block: one self-contained HTML and CSS file, no scripts
docs/images/  the pictures in this README
```

## Privacy

This repo holds **no private data**. [`data/sample/trips_sample.csv`](data/sample/trips_sample.csv) shows each trip's start month, countries, length, stay type, trip type, photo count and confidence. There are no GPS coordinates, exact dates, cities, photo filenames, booking details or names of people I travelled with. Every photo here is already on my blog, and its location data has been stripped. The public country count is checked against a hand-kept list, so it differs slightly from the raw sheet.

## Built with

osxphotos · Python · pandas · SQLite · Google Sheets (`LET`, `FILTER`, `MAXIFS`, `COUNTIFS`, conditional formatting, charts) · HTML and CSS · WordPress · Claude

## Links

- Blog post: [The Travel Archive](https://shesupandaway.com/the-travel-archive/)
- My blog: [shesupandaway.com](https://shesupandaway.com)
- Instagram and TikTok: [@charlotte.upandaway](https://www.instagram.com/charlotte.upandaway)

---

<sub>Designed & built by [Charlotte Gray](https://github.com/charlottegray17). Code is MIT licensed. My travel data, photos and screenshots are mine and aren't covered by the licence.</sub>
