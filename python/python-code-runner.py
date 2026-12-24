"""Python Code Runner - your own Python (pandas) or DuckDB SQL on rows from an Apify Dataset or a JSON array, results back as dataset rows; errors come back as data
Actor: https://apify.com/data_daemon/python-code-runner  (id EokV1Lm140iPjW5Er)
Install: pip install "apify-client>=3" (Python 3.11 or newer)   |   Token: https://console.apify.com/settings/integrations
Plain REST alternative (no SDK): see ../examples/run-sync/run_sync.py
"""
import json
import os

from apify_client import ApifyClient

client = ApifyClient(os.environ["APIFY_TOKEN"])

run_input = {
    'rows': [   {'category': 'a', 'price': 2, 'qty': 3},
        {'category': 'b', 'price': 5, 'qty': 1}],
    'sql': 'SELECT category, sum(price * qty) AS total FROM rows GROUP BY category',
}

run = client.actor("data_daemon/python-code-runner").call(run_input=run_input)
items = list(client.dataset(run.default_dataset_id).iterate_items())
print(f"{len(items)} records")
print(json.dumps(items[0], indent=2, ensure_ascii=False) if items else "no data")
