"""Cutshort Jobs Scraper - Cutshort (cutshort.io) India startup and tech jobs with salary range, experience, skills, remote policy, company profile and full description
Actor: https://apify.com/data_daemon/cutshort-jobs-scraper  (id 3UpZjg2ohiuXiVqsk)
Install: pip install "apify-client>=3" (Python 3.11 or newer)   |   Token: https://console.apify.com/settings/integrations
Plain REST alternative (no SDK): see ../examples/run-sync/run_sync.py
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    'categories': ['Python'],
    'locations': ['Bengaluru'],
    'maxResults': 50,
}

run = client.actor("data_daemon/cutshort-jobs-scraper").call(run_input=run_input)
items = list(client.dataset(run.default_dataset_id).iterate_items())
print(f"{len(items)} records")
print(json.dumps(items[0], indent=2, ensure_ascii=False) if items else "no data")
