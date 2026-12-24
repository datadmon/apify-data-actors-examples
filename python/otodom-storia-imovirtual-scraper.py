"""Otodom, Storia & Imovirtual Scraper - property listings from Otodom (Poland), Storia (Romania) and Imovirtual (Portugal) in one schema: price, price per sqm, area, rooms, floor, address, agency, dates; coordinates and description with details
Actor: https://apify.com/data_daemon/otodom-storia-imovirtual-scraper  (id 3PKAkHaweKxqYj7bO)
Install: pip install "apify-client>=3" (Python 3.11 or newer)   |   Token: https://console.apify.com/settings/integrations
Plain REST alternative (no SDK): see ../examples/run-sync/run_sync.py
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    'portal': 'otodom',
    'transaction': 'sale',
    'propertyTypes': ['apartment'],
    'locations': ['Warszawa'],
    'maxResults': 50,
}

run = client.actor("data_daemon/otodom-storia-imovirtual-scraper").call(run_input=run_input)
items = list(client.dataset(run.default_dataset_id).iterate_items())
print(f"{len(items)} records")
print(json.dumps(items[0], indent=2, ensure_ascii=False) if items else "no data")
