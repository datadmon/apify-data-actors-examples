// Python Code Runner - your own Python (pandas) or DuckDB SQL on rows from an Apify Dataset or a JSON array, results back as dataset rows; errors come back as data
// Actor: https://apify.com/data_daemon/python-code-runner  (id EokV1Lm140iPjW5Er)
// Install: npm i apify-client   |   Token: https://console.apify.com/settings/integrations
// Plain REST alternative (no SDK): see ../examples/run-sync/run_sync.mjs
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    "rows": [
        {
            "category": "a",
            "price": 2,
            "qty": 3
        },
        {
            "category": "b",
            "price": 5,
            "qty": 1
        }
    ],
    "sql": "SELECT category, sum(price * qty) AS total FROM rows GROUP BY category"
};

const run = await client.actor('data_daemon/python-code-runner').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`${items.length} records`);
console.log(JSON.stringify(items[0], null, 2));
