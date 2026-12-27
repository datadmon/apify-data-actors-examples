// Node 18+ (built-in fetch). Set APIFY_TOKEN for API access.
// node run_sync.mjs data_daemon/iimjobs-jobs-scraper '{"queries":["product manager"],"postedWithinDays":7,"maxJobs":20}' --buy 0.11
// node run_sync.mjs --read RUN_ID
// node run_sync.mjs --read-quote RUN_ID
// Each --buy starts a paid order. Add --async to print the ID before waiting for JSON.

// Actor ids (slash in the name becomes a tilde in the URL; the Actor ID works too):
//   data_daemon/iimjobs-jobs-scraper fEBnL9mUQr81TGuh4 | data_daemon/hirist-jobs-scraper z2fAtS4KgvaqkK85b
//   data_daemon/oracle-hcm-jobs-scraper ADeJJ5VJCcUqYI87X | data_daemon/india-ipo-tracker Q8tYzzX5YLgPLbQu4
//   data_daemon/tickertape-stocks-scraper LjrpONBpsSkqWrHs5 | data_daemon/dubai-property-transactions fSoMCyHMdU0YHp4kk
//   data_daemon/uk-gazette-insolvency-notices 4We8IBpLtJp6OkQd8 | data_daemon/foundit-jobs-scraper UdAJvB5H72gNbfQfM
//   data_daemon/luma-events-scraper 51GnTTp3L9zzrKcb7 | data_daemon/instahyre-jobs-scraper GMe0nzJEhMj9PV8Mb
import { pathToFileURL } from 'node:url';

const API = 'https://api.apify.com/v2';
const LOST = 'Check Runs in Apify Console before paying again. Use --read RUN_ID for the existing order.';
const FEEDS = ['data_daemon~india-jobs-feed', '4i5PwMsrMLQ4GCFxH', 'data_daemon~india-jobs-mcp', '0mCza1qIWqj6fu3uj'];
const validId = id => typeof id === 'string' && /^[A-Za-z0-9]{17}$/.test(id);
const QUOTE_KEYS = new Map([
    ['fSoMCyHMdU0YHp4kk', 'ESTIMATE'],       // Dubai transactions
    ['sWQ0zNlAEiVGQhnkG', 'ESTIMATE'],       // Dubai rents
    ['kekPVFHgEf84zp1O2', 'ESTIMATE.json'],  // Abu Dhabi sales
    ['bz1o67CgrEVmAS16O', 'ESTIMATE'],       // US county auctions
    ['eSClXUsJuOu5RdzmW', 'ESTIMATE'],       // NSE filings
    ['exAkYmXl5W8aoBart', 'ESTIMATE'],       // Saudi Etimad tenders
]);

function actorUrl(actor, method, params, maxTotalChargeUsd) {
    const name = actor.replace('/', '~');
    if (!/^[A-Za-z0-9_.-]+(?:~[A-Za-z0-9_.-]+)?$/.test(name) || name === '.' || name === '..') {
        throw new Error('Expected an Actor ID or owner/name');
    }
    if (maxTotalChargeUsd !== undefined) {
        if (FEEDS.some(id => id.toLowerCase() === name.toLowerCase())) {
            throw new Error('Board charges need separate limits. Use the India Jobs Feed example.');
        }
        const usd = String(maxTotalChargeUsd);
        if (!/^[0-9]+(?:[.][0-9]+)?$/.test(usd) || !Number.isFinite(Number(usd)) || Number(usd) <= 0) {
            throw new Error('Enter a positive maximum cost in USD');
        }
        params.set('maxTotalChargeUsd', usd);
    }
    return API + '/acts/' + name + '/' + method + (params.toString() ? '?' + params : '');
}

async function request(url, input) {
    if (!process.env.APIFY_TOKEN) throw new Error('Set APIFY_TOKEN first');
    const post = arguments.length > 1;
    if (post && (!input || Array.isArray(input) || typeof input !== 'object')) {
        throw new Error('Actor input must be a JSON object');
    }
    const headers = { Authorization: 'Bearer ' + process.env.APIFY_TOKEN, 'Content-Type': 'application/json' };
    const options = post ? { method: 'POST', headers, body: JSON.stringify(input) } : { method: 'GET', headers };
    const hint = post ? LOST : 'Retry the read with the same run ID.';
    let res;
    try {
        res = await fetch(url, { ...options, redirect: 'error' });
    } catch {
        throw new Error('Connection failed. ' + hint);
    }
    if (!res.ok) throw new Error('HTTP ' + res.status + '. ' + hint);
    return res;
}

/** One POST. Returns a list, a Buffer for Excel, or text. The server waits up to 300 seconds. */
export async function runSync(actor, input, { format = 'json', fields, maxTotalChargeUsd } = {}) {
    if (!['json', 'jsonl', 'csv', 'xlsx', 'html', 'xml', 'rss'].includes(format)) throw new Error('Check the format');
    const params = new URLSearchParams({ clean: '1', format });
    if (fields) params.set('fields', fields.join(','));
    const url = actorUrl(actor, 'run-sync-get-dataset-items', params, maxTotalChargeUsd);
    const res = await request(url, input);
    try {
        if (format === 'xlsx') return Buffer.from(await res.arrayBuffer());
        if (format !== 'json') return await res.text();
        const rows = await res.json();
        if (!Array.isArray(rows)) throw new Error('Expected a list');
        return rows;
    } catch {
        throw new Error('Unreadable response. ' + LOST);
    }
}

async function waitForRun(runId, pollMs) {
    if (!validId(runId)) throw new Error('Use the run ID from Apify Console');
    let run;
    for (;;) {
        const info = await request(API + '/actor-runs/' + runId);
        run = (await info.json().catch(() => null))?.data;
        if (run?.id !== runId || typeof run?.status !== 'string') {
            throw new Error('Unexpected run response. Retry the read with the same ID.');
        }
        if (run.status === 'SUCCEEDED') break;
        if (!['READY', 'RUNNING', 'ABORTING', 'TIMING-OUT'].includes(run.status)) {
            throw new Error('Run ' + runId + ' ended with ' + run.status + '. Inspect any partial delivery in Console.');
        }
        await new Promise(resolve => setTimeout(resolve, pollMs));
    }
    return run;
}

/** Read a prior estimateOnly run. No dataset request or new order. */
export async function readQuote(runId, pollMs = 10_000) {
    const run = await waitForRun(runId, pollMs);
    const key = QUOTE_KEYS.get(run.actId);
    if (!key) throw new Error('Use a quote run for Dubai sales or rents, Abu Dhabi, US county auctions, NSE or Etimad.');
    if (!validId(run.defaultKeyValueStoreId)) throw new Error('No key-value store ID. Check the quote in Console.');
    const res = await request(API + '/key-value-stores/' + run.defaultKeyValueStoreId + '/records/' + key);
    const quote = await res.json().catch(() => null);
    const stamp = key === 'ESTIMATE.json' ? quote?.checkedAt : quote?.countedAt;
    if (typeof stamp !== 'string' || !stamp.trim()) {
        throw new Error('Unexpected ' + key + ' record. Check the quote run in Console.');
    }
    if (quote.complete === false || quote.available === false) {
        console.error('Incomplete or unavailable quote. Check the warnings before ordering.');
    }
    return quote;
}

/** Wait for an existing run and read every visible item using GET requests only. */
export async function readRun(runId, pollMs = 10_000) {
    const run = await waitForRun(runId, pollMs);
    if (run.statusMessage) console.error(run.statusMessage);
    if (!validId(run.defaultDatasetId)) throw new Error('No dataset ID. Check this run in Console.');
    const items = [];
    let total;
    for (let offset = 0;;) {
        // Keep empty positions while paging. clean=1 can shorten a page before the end.
        const res = await request(API + '/datasets/' + run.defaultDatasetId
            + '/items?skipHidden=1&skipEmpty=0&limit=1000&offset=' + offset);
        const page = await res.json().catch(() => null);
        if (!Array.isArray(page) || page.some(v => !v || typeof v !== 'object' || Array.isArray(v))) {
            throw new Error('Unexpected dataset page. Retry --read with the same ID.');
        }
        const pos = Number(res.headers.get('X-Apify-Pagination-Offset') || NaN);
        const current = Number(res.headers.get('X-Apify-Pagination-Total') || NaN);
        total ??= current;
        if (pos !== offset || !Number.isSafeInteger(current) || total !== current || offset + page.length > total
            || (!page.length && offset < total)) {
            throw new Error('Incomplete or changed dataset. Retry --read with the same ID.');
        }
        items.push(...page.filter(item => Object.keys(item).length));
        offset += page.length;
        if (offset === total) return items;
    }
}

/** Submit once, print the ID before waiting, then read the same run. */
export async function runAsync(actor, input, pollMs = 10_000, { maxTotalChargeUsd } = {}) {
    const res = await request(actorUrl(actor, 'runs', new URLSearchParams(), maxTotalChargeUsd), input);
    const runId = (await res.json().catch(() => null))?.data?.id;
    if (!validId(runId)) throw new Error('No confirmed run ID. ' + LOST);
    console.error('Run ID', runId, 'If interrupted, use --read', runId);
    return readRun(runId, pollMs);
}

async function main(args) {
    if (args[0] === '--read-quote') {
        if (args.length !== 2) throw new Error('Use --read-quote RUN_ID by itself for JSON');
        console.log(JSON.stringify(await readQuote(args[1]), null, 2));
        return;
    }
    let rows;
    if (args.length === 2 && args[0] === '--read') {
        rows = await readRun(args[1]);
    } else {
        const [actor, raw, flag, maxTotalChargeUsd, mode] = args;
        if (flag !== '--buy' || (args.length !== 4 && !(args.length === 5 && mode === '--async'))) {
            throw new Error('Use owner/name JSON_INPUT --buy USD_LIMIT [--async], --read RUN_ID or --read-quote RUN_ID');
        }
        const input = JSON.parse(raw);
        rows = mode === '--async' ? await runAsync(actor, input, 10_000, { maxTotalChargeUsd })
            : await runSync(actor, input, { maxTotalChargeUsd });
    }
    console.error(rows.length, 'records');
    console.log(JSON.stringify(rows, null, 2));
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
    main(process.argv.slice(2)).catch(error => {
        console.error(error instanceof SyntaxError ? 'Invalid JSON. Check the input or download the same run again.' : error.message);
        process.exitCode = 1;
    });
}
