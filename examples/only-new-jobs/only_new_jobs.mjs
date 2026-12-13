// Node 18.3+ with APIFY_TOKEN set. See README.md for billing and recovery.
// node only_new_jobs.mjs --days 3 --max-usd 1.01 iimjobs "product manager"
// node only_new_jobs.mjs --days 3 --max-usd 1.01 hirist "data engineer" "python"
// node only_new_jobs.mjs --max-usd 0.20 foundit "sales manager"
// node only_new_jobs.mjs --max-usd 0.20 instahyre "python" "golang"
import fs from 'node:fs';
import path from 'node:path';
import { randomUUID } from 'node:crypto';
import { pathToFileURL } from 'node:url';
import { parseArgs } from 'node:util';

const API = 'https://api.apify.com/v2';
const ACTORS = { iimjobs: 'data_daemon~iimjobs-jobs-scraper', hirist: 'data_daemon~hirist-jobs-scraper', foundit: 'data_daemon~foundit-jobs-scraper', instahyre: 'data_daemon~instahyre-jobs-scraper' };
const MONITOR_FLAGS = ['onlyNewSinceLastRun', 'onlyNewJobs'];
const STATE_KEY_FIELDS = ['stateName', 'stateKey', 'monitorKey'];
const SKIP_LIST_FIELDS = ['skipJobIds', 'excludeJobIds'];

async function inputSchemaProps(actor, headers) {
    const response = await fetch(`${API}/acts/${actor}/builds/default`, { headers });
    if (!response.ok) throw new Error(`Cannot check input schema (HTTP ${response.status}).`);
    const { data } = await response.json();
    return JSON.parse(data.inputSchema).properties;
}

export async function fetchNewJobs(site, queries, { postedWithinDays = 1, withDescriptions = false, stateDir = '.state', maxUsd } = {}) {
    return deliver(site, stateDir, (seen, pending) =>
        requestJobs(site, queries, postedWithinDays, withDescriptions, maxUsd, seen, pending));
}

async function requestJobs(site, queries, postedWithinDays, withDescriptions, maxUsd, seen, pending) {
    if (!process.env.APIFY_TOKEN) throw new Error('Set APIFY_TOKEN before running this example.');
    const headers = { Authorization: `Bearer ${process.env.APIFY_TOKEN}`, 'Content-Type': 'application/json' };
    const actor = ACTORS[site];
    if (!Number.isInteger(postedWithinDays) || postedWithinDays < 1 || postedWithinDays > 365) {
        throw new Error('Use a whole number of days between 1 and 365.');
    }
    const endpoint = new URL(`${API}/acts/${actor}/run-sync-get-dataset-items?clean=1`);
    if (maxUsd !== undefined) {
        if (!/^[0-9]+(?:\.[0-9]+)?$/.test(String(maxUsd)) || !/[1-9]/.test(String(maxUsd))) {
            throw new Error('Use a positive decimal amount for --max-usd.');
        }
        endpoint.searchParams.set('maxTotalChargeUsd', String(maxUsd));
    }
    if (['iimjobs', 'hirist'].includes(site) && postedWithinDays === 1) {
        console.error("Today only in India. A daily feed can miss yesterday's jobs. Consider --days 3 with --max-usd.");
    }

    const props = await inputSchemaProps(actor, headers);
    const flag = MONITOR_FLAGS.find((key) => key in props);
    const skip = SKIP_LIST_FIELDS.find((key) => key in props);
    if (!flag && !skip) throw new Error('No supported server-side duplicate filter. Stopped before starting a paid run.');
    const input = { queries, postedWithinDays, includeDescription: withDescriptions, maxJobsPerQuery: 200 };
    if (flag) {
        input[flag] = true;
        const name = STATE_KEY_FIELDS.find((key) => key in props);
        // Keep the earlier key so existing feeds reuse their history.
        if (name) input[name] = `${site}-${[...queries].sort().map((q) => q.replace(/ /g, '_')).join('-').slice(0, 30)}`;
    }
    if (skip && seen.size) input[skip] = [...seen.keys()];
    const body = JSON.stringify(input);
    fs.writeFileSync(pending, '', { flag: 'wx' }); // A timeout does not mean the server stopped.
    const response = await fetch(endpoint, { method: 'POST', headers, body });
    if (!response.ok) throw new Error(`Run returned HTTP ${response.status}.`);
    return response.json();
}

function readHistory(statePath) {
    let saved;
    try {
        saved = JSON.parse(fs.readFileSync(statePath, 'utf8'));
    } catch (err) {
        if (err.code !== 'ENOENT') throw err;
        saved = {};
    }
    if (!saved || typeof saved !== 'object' || Array.isArray(saved)) {
        throw new Error('Check the local seen file before starting a paid run.');
    }
    const cutoff = new Date(Date.now() - 120 * 86_400_000).toISOString().slice(0, 10);
    const seen = new Map();
    for (const [id, first] of Object.entries(saved)) {
        if (typeof first !== 'string' || !/^\d{4}-\d{2}-\d{2}$/.test(first) || new Date(first).toISOString().slice(0, 10) !== first) {
            throw new Error('Check the dates in the local seen file before starting a paid run.');
        }
        if (first >= cutoff) seen.set(id, first);
    }

    return seen;
}

async function deliver(site, stateDir, request, file, rows) {
    if (!Object.hasOwn(ACTORS, site)) throw new Error('Unknown job board.');
    fs.mkdirSync(stateDir, { recursive: true });
    const statePath = path.join(stateDir, `${site}-seen.json`);
    const pending = path.join(stateDir, `${site}.pending`);
    const lock = path.join(stateDir, `${site}.lock`);
    try {
        fs.mkdirSync(lock); // Same exclusive directory in Python and Node, before reading history.
    } catch (err) {
        if (err.code !== 'EEXIST') throw err;
        throw new Error(`Feed lock exists at ${lock}. Check for an active copy before recovery.`);
    }
    const fresh = [];
    try {
        if (request && fs.existsSync(pending)) throw new Error('The previous delivery is unconfirmed.');
        if (!request && !fs.existsSync(pending)) throw new Error(`No pending delivery for ${site}.`);
        const seen = readHistory(statePath);
        const items = request ? await request(seen, pending)
            : JSON.parse(fs.readFileSync(file, 'utf8').replace(/^\uFEFF/, ''));
        if (!Array.isArray(items)) throw new Error('Expected a dataset.');
        if (!request && items.length !== rows) throw new Error('The export does not match the dataset row count in Console.');
        const today = new Date().toISOString().slice(0, 10);
        for (const job of items) {
            if ((typeof job.id !== 'string' && !Number.isSafeInteger(job.id)) || !String(job.id).trim()) {
                throw new Error('Missing or unsafe job ID.');
            }
            const id = String(job.id).trim();
            if (!seen.has(id)) {
                seen.set(id, today);
                fresh.push(job);
            }
        }
        const temp = `${statePath}.${randomUUID()}.tmp`;
        try {
            fs.writeFileSync(temp, JSON.stringify(Object.fromEntries(seen)), { flag: 'wx', mode: 0o600 });
            fs.renameSync(temp, statePath);
        } finally {
            fs.rmSync(temp, { force: true });
        }
        fs.unlinkSync(pending);
        console.error(`${items.length} returned, ${fresh.length} new, ${seen.size} IDs retained. Check run limits in Console.`);
    } catch (cause) {
        if (!fs.existsSync(pending)) throw cause;
        throw new Error(`Check the run, its dataset and RUN-SUMMARY in Apify Console before retrying. Use ${site} --recover FILE --rows N.`, { cause });
    } finally {
        fs.rmdirSync(lock);
    }
    return fresh;
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
    const { values, positionals } = parseArgs({
        args: process.argv.slice(2),
        options: { days: { type: 'string', default: '1' }, 'max-usd': { type: 'string' },
            recover: { type: 'string' }, rows: { type: 'string' } },
        allowPositionals: true,
    });
    if (!/^[0-9]+$/.test(values.days)) throw new Error('Use a whole number of days.');
    let jobs;
    if (values.recover !== undefined || values.rows !== undefined) {
        if (!values.recover || !/^\d+$/.test(values.rows ?? '') || positionals.length !== 1 || !Object.hasOwn(ACTORS, positionals[0])) {
            throw new Error('Use SITE --recover FILE --rows N without keywords.');
        }
        jobs = await deliver(positionals[0], '.state', null, values.recover, Number(values.rows));
    } else {
        const site = Object.hasOwn(ACTORS, positionals[0]) ? positionals.shift() : 'iimjobs';
        const queries = positionals.length ? positionals : ['product manager'];
        jobs = await fetchNewJobs(site, queries, { postedWithinDays: Number(values.days), maxUsd: values['max-usd'] });
    }
    for (const job of jobs) {
        console.log(`${(job.postedAt ?? '').slice(0, 10)}  ${job.title ?? ''}  |  ${job.company?.name ?? '(confidential)'}  |  ${(job.locations ?? []).join(', ')}  |  ${job.url ?? ''}`);
    }
}
