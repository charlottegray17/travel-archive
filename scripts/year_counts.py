"""Count photos and videos per year, and how many of them have a location.

Run on a Mac with Apple Photos:
    osxphotos run year_counts.py

osxphotos reads the Photos library read-only. Nothing is moved, edited or uploaded.
Shared-album items (taken by other people) and screenshots are skipped.
"""
import osxphotos
from collections import Counter

db = osxphotos.PhotosDB()
total, loc = Counter(), Counter()
for p in db.photos():
    if p.shared or p.screenshot:
        continue
    y = p.date.year
    total[y] += 1
    if p.location and p.location[0] is not None:
        loc[y] += 1

print("Year  Items  With_location")
for y in sorted(total):
    print(y, total[y], loc[y])
