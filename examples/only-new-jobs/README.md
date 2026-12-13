# Only new jobs, every morning

Use Python 3.9+ or Node.js 18.3+ to read [IIMJobs](https://apify.com/data_daemon/iimjobs-jobs-scraper), [Hirist](https://apify.com/data_daemon/hirist-jobs-scraper), [Foundit](https://apify.com/data_daemon/foundit-jobs-scraper) or [Instahyre](https://apify.com/data_daemon/instahyre-jobs-scraper). No packages are required. Set `APIFY_TOKEN` in your environment or secret manager before a paid search. Recovery runs offline.

## Get yesterday’s jobs as well as today’s

**IIMJobs and Hirist count calendar days in India.** A run at 08:00 with `--days 1` only sees today since midnight. The following morning it misses yesterday’s postings after 08:00. Use an overlapping window for a daily feed.

```bash
python only_new_jobs.py --days 3 --max-usd 1.01 iimjobs "product manager"
node only_new_jobs.mjs --days 3 --max-usd 1.01 hirist "data engineer" "python developer"
```

- `--days 3` covers today and the previous two calendar days. A Monday run that follows a Friday run needs at least four days to include Friday afternoon. A wider window can cost more on the first run and can pick up previously missed jobs.
- `--max-usd 1.01` sets the [maximum total charge for this run](https://docs.apify.com/api/v2/actor-run-sync-get-dataset-items-post). Repeating the command starts a separate run with its own limit. Accounts can have different rates.
- Existing commands without options still request one day and set no extra cost limit. Keywords have a limit of 200 jobs each. For a whole-board sample on IIMJobs or Hirist, use a quoted asterisk, e.g. `python only_new_jobs.py --days 3 --max-usd 1.01 iimjobs "*"`. The per-keyword limit does **not** apply to the whole board.
- Check the run status and `RUN-SUMMARY` in Console for stops and incomplete searches. A cap may leave work unfinished. Fetch the remainder with the same feed and an adequate window after checking the budget. Older jobs can leave the window before they are delivered.

The imported functions take the same options as `fetch_new_jobs("iimjobs", ["product manager"], posted_within_days=3, max_usd="1.01")` in Python and `fetchNewJobs("hirist", ["python"], { postedWithinDays: 3, maxUsd: "1.01" })` in Node.

## What happens on the next run

1. The script checks the current Actor input schema. When supported, `onlyNewSinceLastRun` tells the Actor to remember delivered jobs in your Apify account and skip them before charging. Existing search names stay the same. A name uses the board and the first 30 characters of the sorted, joined keywords. Similar searches can share a name.
2. A local file at `.state/<site>-seen.json` under your **working directory** holds up to 120 days of IDs per board. When `skipJobIds` is available, the script sends those IDs too. This covers overlap across keyword lists and can help when remote history changes. Use one directory per account and keep the file private.
3. The script filters duplicate IDs again before printing. Filtering after download cannot reverse a charge. If the schema has neither supported form of server-side filtering, the script stops before starting a run.

Both clients use the same per-board lock and pending marker. Run one copy at a time in the same working directory. Separate machines, directories and older versions cannot see each other's locks. Clearing history can make older jobs billable again.

## Recover jobs without starting another run

The [synchronous API](https://docs.apify.com/api/v2/actor-run-sync-get-dataset-items-post) can time out after 300 seconds. A run may have delivered jobs even if the client printed nothing. If a request, download or local save fails, `.state/<site>.pending` blocks another paid search on that board.

1. In Apify Console, find the run for this account and board. Wait for it to finish. Even failed or aborted runs can have saved rows. Check the dataset and `RUN-SUMMARY`, including any `unsavedJobIds`.
2. Save the **entire dataset** as a JSON array with the original `id` field. Keep a copy. Use the row count shown in Console. The client checks that count and the IDs but cannot tell if you picked the wrong run. If you confirmed no run started or no rows were saved, use a file containing `[]` and a count of zero.
3. From the original working directory, run **one** of these commands, replacing the board, filename and count. If you set a custom state directory, run from a directory where `.state` points to it.

```bash
python only_new_jobs.py iimjobs --recover jobs.json --rows 37
node only_new_jobs.mjs iimjobs --recover jobs.json --rows 37
```

Recovery merges IDs into local history and prints previously unseen jobs. A row count mismatch or invalid ID leaves the marker in place. After a successful save, you can resume normal searches. The next search sends the merged IDs in `skipJobIds` when supported. Recovery does not change your hosted feed or reverse charges.

If the client was killed, first confirm no copy is still running, then remove only the empty `.state/<site>.lock` directory. Keep any pending marker. History is saved before output, so use the original dataset directly if printing was interrupted after the save.

## Cost examples

At December 2026 list prices with default memory, IIMJobs and Hirist charge $0.005 per job plus $0.001 to start. Getting 50 jobs costs $0.251. A run with only previously delivered jobs can still cost $0.001. Foundit and Instahyre charge $0.0008 per job plus $0.001 to start. The clients leave descriptions off. Job prices are the same with descriptions enabled.

For the existing n8n workflow, see [IIMJobs to Google Sheets and Slack](../../n8n/iimjobs-new-jobs-to-google-sheets-and-slack.json).
