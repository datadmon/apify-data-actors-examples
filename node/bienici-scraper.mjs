// Bien'ici Scraper - Bien'ici property listings in France: price or rent, fees, area, rooms, DPE energy class, description, coordinates, agency, dates
// Actor: https://apify.com/data_daemon/bienici-scraper  (id G8yZc0IT1JS7Ogkz3)
// Install: npm i apify-client   |   Token: https://console.apify.com/settings/integrations
// Plain REST alternative (no SDK): see ../examples/run-sync/run_sync.mjs
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    "transaction": "sale",
    "propertyTypes": [
        "apartment"
    ],
    "locations": [
        "Lyon"
    ],
    "maxResults": 50
};

const run = await client.actor('data_daemon/bienici-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`${items.length} records`);
console.log(JSON.stringify(items[0], null, 2));
