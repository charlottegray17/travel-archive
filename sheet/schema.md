# The spreadsheet, tab by tab

The real sheet is private. This is its structure, so you can see how it fits together or build your own.

Every tab follows the same layout: a title in row 1, a plain-English note in row 2, a purple header row in row 3, and three frozen rows. Blue text is typed in; black text is a formula. Font is Century Gothic, gridlines are hidden, and dates are shown as `d mmm yyyy`.

| Tab | What it holds |
|---|---|
| **Travel Wrapped** | The front page. A dropdown switches between "All time" and any single year. Colour tiles show trips, countries abroad, places, days travelling, days at home, days with no evidence, % of days away, longest trip, photos on trips, days abroad and extended stays. Below them: the most recent trips, and the most-visited countries and places with text bar charts (`█`). |
| **Trip Database** | One row per trip (68 so far, formulas ready to row 203). See the columns below. |
| **Travel Timeline** | Every day since 1 Jan 2016 covered exactly once, as date ranges: year, month, country, city, status (Home / Travelling / Unknown), evidence, confidence, start, end, days and Trip ID. |
| **Accommodations** | Stays booked through Airbnb and Booking.com, matched to trips by date. Private: not included here. |
| **Travel Statistics** | Headline numbers, a by-year table (trips, UK vs abroad, countries abroad, new countries, days travelling, days at home, days unknown) and four column charts. |
| **Blog Ideas** | Pick a Trip ID and the destination and photo count fill in. Topic, angle, content type and status (Idea / Planning / Writing / Published). The status flows back to the Trip Database. |
| **Questions** | Questions the analysis couldn't answer, for me to answer from memory. My answers feed back into trip notes. |
| **Lists** | Settings and dropdowns: home country, the 20 km radius, the 3-day gap rule, the 28-day extended-stay threshold, the territory list and photos per year. |
| **Calc** | Helper columns: each trip split into country and place slots (up to 7 countries and 6 places), domestic vs international, flattened lists for "count once" and "new that year", top-country scoring and days per month. |

## Trip Database columns

| Col | Column | Typed or formula |
|---|---|---|
| A | Trip ID (`2016-01` = first trip of 2016) | typed |
| B | Year | formula |
| C | Countries visited | typed |
| D | Cities or destinations | typed |
| E–F | Earliest / latest confirmed date (first and last located photo) | typed |
| G–H | Estimated arrival / departure | typed |
| I | Duration in days | formula |
| J | Trip type: Solo, Friends, Family or Unknown | dropdown |
| K | Number of photos | typed |
| L | Confidence: High, Medium or Low | dropdown |
| M | Evidence notes (why that confidence) | typed |
| N | Apple Photos album | typed |
| O | Personal notes | typed |
| P | Blog post link | formula |
| Q | Blog status | formula |
| R | Stay type: Trip or Extended stay | formula |

The public sample in [`data/sample/trips_sample.csv`](../data/sample/trips_sample.csv) keeps only the trip ID, year, start month, countries, duration, stay type, trip type, photo count and confidence.
