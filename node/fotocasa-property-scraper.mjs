// Fotocasa Scraper - Fotocasa property listings in Spain: price, price cuts, area, bedrooms, address, coordinates, full description, agency or private owner, publication time
// Actor: https://apify.com/data_daemon/fotocasa-property-scraper  (id GLrUNCWWg3xeWMaU7)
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
        "Madrid"
    ],
    "maxResults": 50
};

const run = await client.actor('data_daemon/fotocasa-property-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`${items.length} records`);
console.log(JSON.stringify(items[0], null, 2));
