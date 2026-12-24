"""RealForeclose & RealTaxDeed Auctions + Ohio Sheriff Sales - US county foreclosure, tax deed and sheriff sale auctions from 183 county sites in Florida, Ohio, Colorado, Arizona and New Jersey: sale day, case and parcel number, address, opening bid, judgment amount, status and sold amount
Actor: https://apify.com/data_daemon/realforeclose-realtaxdeed-auctions  (id bz1o67CgrEVmAS16O)
Install: pip install "apify-client>=3" (Python 3.11 or newer)   |   Token: https://console.apify.com/settings/integrations
Plain REST alternative (no SDK): see ../examples/run-sync/run_sync.py
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    'counties': ['Orange FL foreclosure'],
    'daysBack': 0,
    'daysAhead': 7,
    'status': 'upcoming',
    'maxItems': 50,
}

run = client.actor("data_daemon/realforeclose-realtaxdeed-auctions").call(run_input=run_input)
items = list(client.dataset(run.default_dataset_id).iterate_items())
print(f"{len(items)} records")
print(json.dumps(items[0], indent=2, ensure_ascii=False) if items else "no data")
