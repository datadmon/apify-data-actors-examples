"""Fotocasa Scraper - Fotocasa property listings in Spain: price, price cuts, area, bedrooms, address, coordinates, full description, agency or private owner, publication time
Actor: https://apify.com/data_daemon/fotocasa-property-scraper  (id GLrUNCWWg3xeWMaU7)
Install: pip install "apify-client>=3" (Python 3.11 or newer)   |   Token: https://console.apify.com/settings/integrations
Plain REST alternative (no SDK): see ../examples/run-sync/run_sync.py
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    'transaction': 'sale',
    'propertyTypes': ['apartment'],
    'locations': ['Madrid'],
    'maxResults': 50,
}

run = client.actor("data_daemon/fotocasa-property-scraper").call(run_input=run_input)
items = list(client.dataset(run.default_dataset_id).iterate_items())
print(f"{len(items)} records")
print(json.dumps(items[0], indent=2, ensure_ascii=False) if items else "no data")
