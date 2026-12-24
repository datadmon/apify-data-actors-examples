"""Career Site Jobs API - jobs from company career sites on Workday, Greenhouse, Lever, Ashby and SmartRecruiters in one schema: title, location, remote, salary range, date, full description, apply URL; cross-company search and only-new mode
Actor: https://apify.com/data_daemon/career-site-jobs-scraper  (id 3HfhejYK8brznYLcG)
Install: pip install "apify-client>=3" (Python 3.11 or newer)   |   Token: https://console.apify.com/settings/integrations
Plain REST alternative (no SDK): see ../examples/run-sync/run_sync.py
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    'careerSiteUrls': ['https://boards.greenhouse.io/airbnb', 'https://jobs.lever.co/palantir'],
    'keywords': ['engineer'],
    'maxJobsPerSite': 50,
}

run = client.actor("data_daemon/career-site-jobs-scraper").call(run_input=run_input)
items = list(client.dataset(run.default_dataset_id).iterate_items())
print(f"{len(items)} records")
print(json.dumps(items[0], indent=2, ensure_ascii=False) if items else "no data")
