"""Company Domain Finder - company names to official domains and websites with a confidence score, the LinkedIn company page, social links, logo and alternatives; domains to LinkedIn and social links
Actor: https://apify.com/data_daemon/company-domain-finder  (id roygup1whhOGJLYtw)
Install: pip install "apify-client>=3" (Python 3.11 or newer)   |   Token: https://console.apify.com/settings/integrations
Plain REST alternative (no SDK): see ../examples/run-sync/run_sync.py
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    'companyNames': ['Stripe', 'Siemens', 'Tata Consultancy Services'],
    'verifyWebsite': True,
}

run = client.actor("data_daemon/company-domain-finder").call(run_input=run_input)
items = list(client.dataset(run.default_dataset_id).iterate_items())
print(f"{len(items)} records")
print(json.dumps(items[0], indent=2, ensure_ascii=False) if items else "no data")
