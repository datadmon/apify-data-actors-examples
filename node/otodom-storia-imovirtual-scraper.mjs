// Otodom, Storia & Imovirtual Scraper - property listings from Otodom (Poland), Storia (Romania) and Imovirtual (Portugal) in one schema: price, price per sqm, area, rooms, floor, address, agency, dates; coordinates and description with details
// Actor: https://apify.com/data_daemon/otodom-storia-imovirtual-scraper  (id 3PKAkHaweKxqYj7bO)
// Node.js 22.15+     npm install apify-client@3
// Run with no arguments to see the input offline. Set APIFY_TOKEN for the next two commands.
// node otodom-storia-imovirtual-scraper.mjs --buy USD_LIMIT    Paid order. The USD limit applies to this run.
// node otodom-storia-imovirtual-scraper.mjs --read RUN_ID      Read an existing run without ordering again.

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

const args = process.argv.slice(2);
if (args.length === 0) {
    console.log(JSON.stringify(input, null, 2));
    console.log('Preview only. Paid order. The USD limit applies to this run. Use --buy USD_LIMIT or --read RUN_ID.');
} else {
    await main();
}

async function main() {
    const [mode, value] = args;
    const limit = Number(value);
    const buy = mode === '--buy' && /^[0-9]+(?:[.][0-9]{1,2})?$/.test(value)
        && Number.isFinite(limit) && limit > 0;
    const read = mode === '--read' && /^[A-Za-z0-9]{17}$/.test(value);
    if (args.length !== 2 || (!buy && !read)) {
        throw new Error('Use --buy with a positive USD limit in whole cents, or --read with a run ID');
    }
    if (!process.env.APIFY_TOKEN) throw new Error('Set APIFY_TOKEN first');
    const { ApifyClient } = await import('apify-client');
    // The first request can succeed even if its response is lost.
    const client = new ApifyClient({ token: process.env.APIFY_TOKEN, maxRetries: 0 });
    let runId = value;
    if (buy) {
        try {
            const started = await client.actor('data_daemon/otodom-storia-imovirtual-scraper').start(
                input, { maxTotalChargeUsd: limit }
            );
            runId = started.id;
        } catch {
            throw new Error('No run ID received. Check Runs in Apify Console before ordering again.');
        }
        console.log('Run ID', runId);
        console.log('If interrupted, use --read', runId);
    }

    const run = await client.run(runId).waitForFinish();
    if (run?.actId !== '3PKAkHaweKxqYj7bO' || run.status !== 'SUCCEEDED') {
        throw new Error('Check the Actor, run status and any partial results in Apify Console.');
    }
    console.log(run.status, run.statusMessage ?? '');
    let count = 0;
    for await (const item of client.dataset(run.defaultDatasetId).listItems({ chunkSize: 1000 })) {
        count += 1;
        if (count === 1) console.log(JSON.stringify(item, null, 2));
    }
    console.log(count, 'records');
}
