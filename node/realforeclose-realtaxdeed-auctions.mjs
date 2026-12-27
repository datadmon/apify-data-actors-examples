// RealForeclose & RealTaxDeed Auctions + Ohio Sheriff Sales - US county foreclosure, tax deed and sheriff sale auctions from 183 county sites in Florida, Ohio, Colorado, Arizona and New Jersey: sale day, case and parcel number, address, opening bid, judgment amount, status and sold amount
// Actor: https://apify.com/data_daemon/realforeclose-realtaxdeed-auctions  (id bz1o67CgrEVmAS16O)
// Node.js 22.15+     npm install apify-client@3
// Run with no arguments to see the input offline. Set APIFY_TOKEN for the next two commands.
// node realforeclose-realtaxdeed-auctions.mjs --buy USD_LIMIT    Paid order. The USD limit applies to this run.
// node realforeclose-realtaxdeed-auctions.mjs --read RUN_ID      Read an existing run without ordering again.

const input = {
    "counties": [
        "Orange FL foreclosure"
    ],
    "daysBack": 0,
    "daysAhead": 7,
    "status": "upcoming",
    "maxItems": 50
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
            const started = await client.actor('data_daemon/realforeclose-realtaxdeed-auctions').start(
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
    if (run?.actId !== 'bz1o67CgrEVmAS16O' || run.status !== 'SUCCEEDED') {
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
