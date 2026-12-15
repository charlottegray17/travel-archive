# Formulas worth a closer look

Everything on the dashboard is calculated. Nothing is typed twice.

## Trip ID as a year sequence
`2016-01` means the first trip of 2016, not January. It's stored as a date and formatted `yyyy-mm`, so it sorts properly and can be matched by year.

## Year, from whichever date exists
```
=IF(A4="","",IF(N(G4)>0,YEAR(G4),IF(N(E4)>0,YEAR(E4),"")))
```
Uses the estimated arrival if there is one, otherwise the first confirmed date. `N()` turns blanks and text into 0, so half-filled rows don't break.

## Duration
```
=IF(AND(N(G4)>0,N(H4)>0),H4-G4+1,"")
```
Counts both the first and last day.

## Trip or extended stay
```
=IF(A4="","",IF(N(I4)>=Lists!$C$10,"Extended stay","Trip"))
```
The 28-day threshold lives on the Lists tab, so it can be changed in one place.

## Blog status rolls up from Blog Ideas
Nested `COUNTIFS` pick the most advanced status for each trip: Published, then Writing, then Planning, then Idea, otherwise "No ideas yet".

## Longest trip, as a sentence
`LET` + `MAXIFS` + `INDEX/MATCH` return something like `2022-07: Aruba, Netherlands, 27 days`.

## Matching a booking to a trip
`LET` + `FILTER` find the trip whose dates overlap the stay, then `HYPERLINK("#gid=…&range=A…")` jumps straight to that trip's row.

## Counting each country once
Each trip's countries are split into up to seven slots on the Calc tab, then flattened into one list. The home country and anything on the territory list can be excluded by a setting. This is where the [three-country bug](../README.md#bugs-fixed) lived.

## A note on dates
The sheet's locale is US, so every date in a formula is written with `DATE()` rather than typed, to avoid day/month mix-ups.
