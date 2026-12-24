// Idealista Scraper - Idealista property listings in Spain, Italy and Portugal: price, price cuts, area, rooms, floor, coordinates, agency or private owner; homes, rooms, offices, garages and land, for sale or for rent
// Actor: https://apify.com/data_daemon/idealista-scraper  (id kVyXvHbeTBOpRYN48)
// Install: npm i apify-client   |   Token: https://console.apify.com/settings/integrations
// Plain REST alternative (no SDK): see ../examples/run-sync/run_sync.mjs
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    "country": "es",
    "transaction": "sale",
    "locations": [
        "Madrid"
    ],
    "maxResults": 50
};

const run = await client.actor('data_daemon/idealista-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`${items.length} records`);
console.log(JSON.stringify(items[0], null, 2));
