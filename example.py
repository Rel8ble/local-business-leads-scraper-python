"""City + business type -> leads.csv (open Overture Maps data)

Usage: python example.py "Austin, TX" "dentist,plumber"
"""
import csv
import os
import sys

from apify_client import ApifyClient

ACTOR_ID = "rel8ble/local-business-leads-scraper"
FIELDS = ["name", "category", "phone", "email", "website", "facebook", "instagram", "linkedin",
          "address", "city", "postalCode", "region", "country", "latitude", "longitude",
          "operatingStatus", "confidence", "placeId"]


def main():
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        sys.exit("Set APIFY_TOKEN first (Apify Console > Settings > API & Integrations).")
    location = sys.argv[1] if len(sys.argv) > 1 else "Austin, TX"
    categories = (sys.argv[2] if len(sys.argv) > 2 else "dentist").split(",")

    client = ApifyClient(token)
    run = client.actor(ACTOR_ID).call(run_input={
        "locations": [location],
        "categories": [c.strip() for c in categories if c.strip()],
        "maxResultsPerSearch": 100,   # per location x category; 0 = all
        "withEmailOnly": False,
    })
    rows = list(client.dataset(run.default_dataset_id).iterate_items())

    with open("leads.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k) for k in FIELDS})

    def pct(key):
        return f"{100 * sum(1 for r in rows if r.get(key)) / max(len(rows), 1):.0f}%"
    print(f"{len(rows)} leads -> leads.csv | phone {pct('phone')}, website {pct('website')}, email {pct('email')}")


if __name__ == "__main__":
    main()
