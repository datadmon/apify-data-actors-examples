"""ImmoScout24 Scraper - ImmoScout24 property listings in Germany: price or cold rent, area, rooms, address, coordinates, private or agency; warm rent, deposit, year built and energy data with details
Actor: https://apify.com/data_daemon/immobilienscout24-property-scraper  (id t9lVYi6yaQHMz9anb)
Install: pip install "apify-client>=3" (Python 3.11 or newer)   |   Token: https://console.apify.com/settings/integrations
Plain REST alternative (no SDK): see ../examples/run-sync/run_sync.py
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    'transaction': 'rent',
    'propertyTypes': ['apartment'],
    'locations': ['Berlin'],
    'maxResults': 50,
}

run = client.actor("data_daemon/immobilienscout24-property-scraper").call(run_input=run_input)
items = list(client.dataset(run.default_dataset_id).iterate_items())
print(f"{len(items)} records")
print(json.dumps(items[0], indent=2, ensure_ascii=False) if items else "no data")
