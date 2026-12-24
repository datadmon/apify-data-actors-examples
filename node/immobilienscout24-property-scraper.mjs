// ImmoScout24 Scraper - ImmoScout24 property listings in Germany: price or cold rent, area, rooms, address, coordinates, private or agency; warm rent, deposit, year built and energy data with details
// Actor: https://apify.com/data_daemon/immobilienscout24-property-scraper  (id t9lVYi6yaQHMz9anb)
// Install: npm i apify-client   |   Token: https://console.apify.com/settings/integrations
// Plain REST alternative (no SDK): see ../examples/run-sync/run_sync.mjs
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    "transaction": "rent",
    "propertyTypes": [
        "apartment"
    ],
    "locations": [
        "Berlin"
    ],
    "maxResults": 50
};

const run = await client.actor('data_daemon/immobilienscout24-property-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`${items.length} records`);
console.log(JSON.stringify(items[0], null, 2));
