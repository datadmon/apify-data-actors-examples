# Only new jobs, every morning

Use Python 3.9+ or Node.js 18.3+ to read [IIMJobs](https://apify.com/data_daemon/iimjobs-jobs-scraper), [Hirist](https://apify.com/data_daemon/hirist-jobs-scraper), [Foundit](https://apify.com/data_daemon/foundit-jobs-scraper) or [Instahyre](https://apify.com/data_daemon/instahyre-jobs-scraper). No packages are required. Set `APIFY_TOKEN` in your environment or secret manager first. Each command starts a paid run.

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

Run one copy at a time against the same history. Changing or clearing the history can make older jobs billable again. After a timeout, interrupted download or failed save, **check the existing run and recover its dataset in Console before retrying**. The [synchronous API](https://docs.apify.com/api/v2/actor-run-sync-get-dataset-items-post) can time out after 300 seconds. A run may have delivered jobs and updated its history even if the client printed nothing. Check IIMJobs `RUN-SUMMARY.unsavedJobIds` for jobs that need to be passed in `skipJobIds` if they are missing from local history.

## Cost examples

At December 2026 list prices with default memory, IIMJobs and Hirist charge $0.005 per job plus $0.001 to start. Getting 50 jobs costs $0.251. A run with only previously delivered jobs can still cost $0.001. Foundit and Instahyre charge $0.0008 per job plus $0.001 to start. The clients leave descriptions off. Job prices are the same with descriptions enabled.

For the existing n8n workflow, see [IIMJobs to Google Sheets and Slack](../../n8n/iimjobs-new-jobs-to-google-sheets-and-slack.json).
