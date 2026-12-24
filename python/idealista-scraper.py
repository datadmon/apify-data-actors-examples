"""Idealista Scraper - Idealista property listings in Spain, Italy and Portugal: price, price cuts, area, rooms, floor, coordinates, agency or private owner; homes, rooms, offices, garages and land, for sale or for rent
Actor: https://apify.com/data_daemon/idealista-scraper  (id kVyXvHbeTBOpRYN48)
Install: pip install "apify-client>=3" (Python 3.11 or newer)   |   Token: https://console.apify.com/settings/integrations
Plain REST alternative (no SDK): see ../examples/run-sync/run_sync.py
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    'country': 'es',
    'transaction': 'sale',
    'locations': ['Madrid'],
    'maxResults': 50,
}

run = client.actor("data_daemon/idealista-scraper").call(run_input=run_input)
items = list(client.dataset(run.default_dataset_id).iterate_items())
print(f"{len(items)} records")
print(json.dumps(items[0], indent=2, ensure_ascii=False) if items else "no data")
