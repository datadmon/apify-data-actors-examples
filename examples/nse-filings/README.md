# NSE announcements and quarterly results in SQLite

Search historical announcements, compare standalone and consolidated results, and check the cost of filling a gap in your data. Use `nse_filings.py` with Python 3.10+ and its standard library to work offline. The [optional date range client](#order-a-date-range-with-a-total-limit) can count or purchase announcements on Apify.

## Try four real rows for free

In this folder, run

```sh
python nse_filings.py
python nse_filings.py load trial.sqlite sample.json
python nse_filings.py load trial.sqlite sample.json
```

The first command runs in memory. The second creates a local database. The third reads the same four rows and reports four unchanged. Use a separate database for your own exports.

The [sample](sample.json) contains selected public fields from two announcements and two financial results. On 14 December 2026, IL&FS Engineering filed [consolidated](https://nsearchives.nseindia.in/corporate/xbrl/INTEGRATED_FILING_INDAS_1765246_14122026031156_WEB.xml) and [standalone](https://nsearchives.nseindia.in/corporate/xbrl/INTEGRATED_FILING_INDAS_1765244_14122026031048_WEB.xml) figures for the same quarter. Revenue is identical. Net profit differs by ₹212,000. Grouping just by company and period would mix the two reports.

In SQLite, compare the filings and keep their source links.

```sql
SELECT filed_on, period_end, basis, currency, revenue, net_profit, eps_basic, source_url
FROM nse_filings
WHERE report_type = 'financialResults'
  AND symbol = 'IL&FSENGG' AND period_end = '2026-09-30'
ORDER BY basis;
```

| Basis | Revenue (INR) | Net profit (INR) | Basic EPS (INR) |
|---|---:|---:|---:|
| Consolidated | 399,700,000 | -72,685,000 | -0.55 |
| Standalone | 399,700,000 | -72,897,000 | -0.56 |

The filing date and reporting period are separate. Amounts are in full currency units, even if the printed statement shows lakhs. A missing value stays SQL NULL. The numeric fields are stored as text to preserve the exported number's digits after JSON decoding. Check the currency and cast explicitly for calculations.

## Check the price before ordering

[Daemon Data's NSE Actor](https://apify.com/data_daemon/nse-corporate-announcements) counts an input free with `estimateOnly` set to true. It charges for delivered rows when you turn that option off. Daemon Data earns money on paid use. For the original documents see [NSE announcements](https://www.nseindia.com/companies-listing/corporate-filings-announcements) and [NSE integrated filings](https://www.nseindia.com/companies-listing/corporate-integrated-filing).

Paste this into the Actor's JSON editor for an estimate. Dates apply to the filing date in India.

```json
{
  "reports": ["announcements", "financialResults"],
  "segments": ["equities"],
  "fromDate": "2026-12-14",
  "toDate": "2026-12-14",
  "maxItems": 10,
  "estimateOnly": true
}
```

Download the `ESTIMATE` record from the run's default key-value store. Check it locally.

```sh
python nse_filings.py cost ESTIMATE.json
```

The script checks the report counts, the price and both totals. It refuses incomplete and approximate quotes. It shows the cost with your per-report limit and with all rows. Here ten rows in each of two reports would cost at most $0.10 at the $5 per 1,000 list price. Plans can have lower rates. An estimate reads lists and skips individual XBRL files. A missing or unreadable file can reduce delivery.

For an export, choose your own maximum cost in Apify and use the same input with `estimateOnly` set to false. Keep `maxItems` at 10 for the small trial. The unlimited input has `maxItems` set to zero. The quoted limit rounds **up** to cents. Confirm that your plan has enough unused monthly allowance. Lists can change between count and delivery. The [date selector](https://datadmon.github.io/actors/nse-corporate-announcements/#announcement-history) supplies shorter historical inputs.

## Import exports and keep revisions

Export your dataset from Apify as JSON Lines, keeping all fields. The script reads a line at a time. A JSON array also works for smaller files. Keep your original exports.

```sh
python nse_filings.py load filings.sqlite december.jsonl january.jsonl --expected-rows 3 2
```

Replace `3 2` with the actual row counts of the two finished datasets, in file order. Use the delivered counts from Apify. An estimate can differ. The script counts records in each file before removing duplicates and rolls back the whole import if either count is wrong or a line is truncated. The flag is optional. Without it, a missing final line can go unnoticed.

Matching counts do not prove the run covered all requested dates. Check the run status and warnings too. If the transfer failed, download the same dataset again. Importing files again is free and cannot reverse an Apify charge.

For recurring updates, enable `onlyNew` on the first delivery, give the feed a unique `stateName` and run it sequentially with consistent filters. A normal export does not set that history. Check row limits, warnings and date coverage before advancing your window.

The key is the report type and the exchange filing ID. Each distinct version is kept. Changes in `scrapedAt` and `changeType` alone do not create another version. Keep the same export columns, since a change in columns or other fields also creates a variant. The original business fields are in `row_json`. Check ambiguous IDs before aggregating.

```sql
SELECT report_type, filing_id, count(*) AS variants
FROM nse_filings
GROUP BY report_type, filing_id
HAVING count(*) > 1;
```

Find recent announcements with an attachment, retaining the category and date.

```sql
SELECT filed_on, symbol, category, filing_id, source_url
FROM nse_filings
WHERE report_type = 'announcements' AND source_url IS NOT NULL
ORDER BY filed_on DESC, filing_id DESC
LIMIT 20;
```

Run the offline tests with `python -m unittest test_nse_filings` from this folder.

## Order a date range with a total limit

The optional `nse_history.py` client is for one-time imports of **all equity announcements** between two inclusive Indian filing dates. It splits the range by month, with May and August 2026 split again at the 15th. Try a single day first. It does not maintain an `onlyNew` feed.

See the exact count requests offline, without a token.

```sh
python nse_history.py preview 2026-01-01 2026-12-25
```

To count on Apify, install `apify-client==2.5.1` with `python -m pip install apify-client==2.5.1`. Set `APIFY_TOKEN` in your environment. Keep the token out of commands, scripts and shared files. Choose a **new private folder** for the quote. Only use one process in that folder at a time.

```sh
python nse_history.py quote dec14 2026-12-14 2026-12-14
python nse_history.py show dec14
```

`quote` starts one count per window, each with `estimateOnly` on and a $0 charge limit. `show` reads the saved estimates offline. Check the dates, counts, prices and `combined_limits_usd`. Each run has its own limit rounded up to cents. Those limits can add up to a few cents more than one long run. Check the remaining monthly [Apify allowance](https://apify.com/pricing) for the whole order.

**Paid step.** Only run `buy` after you have decided how much to spend. For example, `python nse_history.py buy dec14 --max-total-usd 0.10` authorizes at most ten cents for the whole order. It will decline a larger quote before starting any purchases. The client checks the saved estimates against Apify and uses the quoted Actor build, row count and per-run limit. A price or list change, a runtime limit or an incomplete dataset can stop delivery after some charges. A multi-run order cannot be rolled back.

Keep the entire folder, including `quotes.json`, `approved.json`, the dated receipts and the original JSON Lines files. The database is `announcements.sqlite`. To download existing purchases after an interruption, use

```sh
python nse_history.py collect dec14
```

`collect` starts no runs. If a submission lost its response, find the original run in Apify Console by its input, date and submission time. Use `python nse_history.py collect dec14 --attach 2026-12-14 RUN_ID` with that run's ID and the first date of its window. If the run is missing, failed or partial, inspect Console before deciding what to do. Never delete a receipt to force another purchase. A fresh folder cannot detect purchases in other folders.

Review `unstarted_windows`. To authorize the rest, repeat `buy` in the **same folder** with the full original spending limit. It skips completed windows. Download soon, before the run's storage expires.

### Recover rows from an incomplete run

A lower spending limit, a timeout or a new filing after the count can leave a paid run incomplete. First check the original run in Apify Console. Match its Actor, input, dates and submission time. Use the window’s **first date** and that **run ID** to inspect the rows already delivered.

```sh
python nse_history.py collect dec14 --partial 2026-12-14 RUN_ID
```

This command makes read-only requests. It checks the approved window, build, input, effective limit, charges, dataset and filing IDs. It requires a finished run with a positive charged count that matches the stored rows. If those checks fail, keep the receipts and inspect the original run in Console.

The output gives the location of `rows.jsonl` and its `receipt.json` under `partial/`. The receipt shows the requested and effective limits and the recovered count. **Treat these rows as incomplete**, even when the count matches the quote. A new filing can replace one you expected. No row enters SQLite, no completion marker is written, and no other window starts. Keep the original order folder. Starting over can charge you twice.

The order and recovery examples were tested with simulated Apify responses. Run all offline tests here with `python -m unittest discover`.
