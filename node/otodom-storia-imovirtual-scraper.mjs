// Otodom, Storia & Imovirtual Scraper - property listings from Otodom (Poland), Storia (Romania) and Imovirtual (Portugal) in one schema: price, price per sqm, area, rooms, floor, address, agency, dates; coordinates and description with details
// Actor: https://apify.com/data_daemon/otodom-storia-imovirtual-scraper  (id 3PKAkHaweKxqYj7bO)
// Install: npm i apify-client   |   Token: https://console.apify.com/settings/integrations
// Plain REST alternative (no SDK): see ../examples/run-sync/run_sync.mjs
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const input = {
    "portal": "otodom",
    "transaction": "sale",
    "propertyTypes": [
        "apartment"
    ],
    "locations": [
        "Warszawa"
    ],
    "maxResults": 50
};

const run = await client.actor('data_daemon/otodom-storia-imovirtual-scraper').call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(`${items.length} records`);
console.log(JSON.stringify(items[0], null, 2));
