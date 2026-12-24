"""SpyFu Scraper - SpyFu's SEO and Google Ads estimates for a list of domains, one row per domain: organic keywords, clicks and value, paid keywords, estimated monthly ad budget, competitors, and monthly history in the full report
Actor: https://apify.com/data_daemon/spyfu-seo-ppc-scraper  (id gX884VVsAaAkEctN7)
Install: pip install "apify-client>=3" (Python 3.11 or newer)   |   Token: https://console.apify.com/settings/integrations
Plain REST alternative (no SDK): see ../examples/run-sync/run_sync.py
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    'domains': ['shopify.com', 'hubspot.com', 'apify.com'],
    'mode': 'overview',
    'countryCode': 'US',
}

run = client.actor("data_daemon/spyfu-seo-ppc-scraper").call(run_input=run_input)
items = list(client.dataset(run.default_dataset_id).iterate_items())
print(f"{len(items)} records")
print(json.dumps(items[0], indent=2, ensure_ascii=False) if items else "no data")
