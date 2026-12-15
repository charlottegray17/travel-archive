"""Export photo metadata to one CSV per year, with privacy built in.

Run on a Mac with Apple Photos:
    osxphotos run export_all_years.py
    osxphotos run export_all_years.py --gps round --home 51.5,-0.12 --home-radius-km 20

What it writes (to ./photos_metadata/ by default, which .gitignore keeps out of git):
    date_taken_local, tz_offset_hours, is_video, [latitude, longitude],
    place_name, city, state_region, country, albums

Privacy defaults:
  * GPS coordinates are OFF unless you ask for them (--gps round or --gps full).
    "round" keeps 1 decimal place, roughly 11 km, enough for trips but not addresses.
  * --home LAT,LON with --home-radius-km N drops every photo taken near home.
  * No photo filenames or UUIDs are written.
  * Shared-album items (other people's photos) and screenshots are skipped.

osxphotos reads the Photos library read-only. Nothing is moved, edited or uploaded.
"""
import argparse
import csv
import math
import os
import zipfile
from collections import Counter

import osxphotos


def parse_args():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default="photos_metadata", help="output folder (default: ./photos_metadata)")
    ap.add_argument("--gps", choices=["off", "round", "full"], default="off",
                    help="include coordinates? off (default), round (1 d.p., ~11 km) or full")
    ap.add_argument("--home", help="home location as LAT,LON (used only for filtering, never written)")
    ap.add_argument("--home-radius-km", type=float, default=0,
                    help="drop photos taken within this many km of --home")
    ap.add_argument("--zip", action="store_true", help="also bundle the CSVs into one zip")
    return ap.parse_args()


def km_between(a, b):
    """Great-circle distance in km between two (lat, lon) pairs."""
    lat1, lon1, lat2, lon2 = map(math.radians, (*a, *b))
    h = math.sin((lat2 - lat1) / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2
    return 6371 * 2 * math.asin(math.sqrt(h))


def addr(p, field):
    try:
        return getattr(p.place.address, field) or ""
    except Exception:
        return ""


def main():
    args = parse_args()
    home = tuple(float(x) for x in args.home.split(",")) if args.home else None
    os.makedirs(args.out, exist_ok=True)

    cols = ["date_taken_local", "tz_offset_hours", "is_video"]
    if args.gps != "off":
        cols += ["latitude", "longitude"]
    cols += ["place_name", "city", "state_region", "country", "albums"]

    files, writers, counts, skipped_home = {}, {}, Counter(), 0
    for p in osxphotos.PhotosDB().photos():
        if p.shared or p.screenshot:
            continue
        lat, lon = p.location if p.location else (None, None)
        if home and args.home_radius_km and lat is not None:
            if km_between(home, (lat, lon)) <= args.home_radius_km:
                skipped_home += 1
                continue

        y = p.date.year
        if y not in writers:
            files[y] = open(os.path.join(args.out, f"photos_{y}.csv"), "w", newline="", encoding="utf-8")
            writers[y] = csv.writer(files[y])
            writers[y].writerow(cols)

        row = [p.date.isoformat(), (p.tzoffset or 0) / 3600, p.ismovie]
        if args.gps == "round":
            row += [round(lat, 1) if lat is not None else "", round(lon, 1) if lon is not None else ""]
        elif args.gps == "full":
            row += [lat if lat is not None else "", lon if lon is not None else ""]
        row += [p.place.name if p.place else "", addr(p, "city"), addr(p, "state_province"),
                addr(p, "country"), "; ".join(p.albums)]
        writers[y].writerow(row)
        counts[y] += 1

    for fh in files.values():
        fh.close()

    if args.zip:
        zip_path = os.path.join(args.out, "photos_metadata_all_years.zip")
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
            for y in sorted(counts):
                z.write(os.path.join(args.out, f"photos_{y}.csv"), f"photos_{y}.csv")
        print("Wrote", zip_path)

    for y in sorted(counts):
        print(y, counts[y])
    if skipped_home:
        print(f"Skipped {skipped_home} photos taken near home")


if __name__ == "__main__":
    main()
