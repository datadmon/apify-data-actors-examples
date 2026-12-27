# Compare Saudi government awards across Etimad exports

Which suppliers appear on two or more awards from the same agency? This Python example combines several JSON or JSON Lines downloads. It counts distinct tenders and keeps bids and awards in separate CSV files. All processing stays on your computer.

## Try the example

Run the following commands in this folder with Python 3.10 or later. No packages, token or network access are needed.

```sh
python etimad_awards.py
python etimad_awards.py sample.json sample.json --out example-report
```

Open `example-report/agency-suppliers.csv`. The [fictional sample](sample.json) has four tenders. Loading it twice produces eight input rows, four repeats and four tenders.

Example Supplier A appears on three bids for Example agency A and two awards worth SAR 160.00 together. One of those tenders has two winners. Only SAR 60.00 of that tender's SAR 100.00 goes to Supplier A. The third bid has no published winner in this export. Its outcome is unknown.

| File | What to look for |
|---|---|
| `agency-suppliers.csv` | Sort by `awardedTenders`. Look for two or more distinct awards in a row. Check `bidsWithoutNamedWinner` and `awardsWithoutMatchingBid` before comparing counts. |
| `tenders.csv` | One row per unambiguous tender ID. Compare the reported amount with the sum of the disclosed awards. |
| `bids.csv` | Each published bid, its offer and technical result. A blank `namedAsWinner` means there was no named recipient. Zero means the exact name was absent from the winner list. |
| `winners.csv` | Each award line with its own amount. Use the `check` column before summing any amounts. |
| `conflicts.csv` | Every occurrence of an ID whose compared facts differ. File and row numbers start at one. For JSON Lines, the row number is the line number. Resolve conflicting copies against the source before including them. |

A pair's `reconciledSar` is blank if there are no awards or even one award cannot be reconciled. For a tender to reconcile, every named winner must occur once, every award amount must be present and their sum must match `awardTotalSar` in whole halalas. A zero amount and a missing amount are different. A document fee is never a contract value.

## Load your own batches

Use the full nested JSON export from the [Saudi Etimad Tenders Actor](https://apify.com/data_daemon/saudi-etimad-tenders) with `stage` set to `awarded` and `includeDetails` enabled. Keep the original files. Give each comparison a new output directory.

```sh
python etimad_awards.py first.json second.jsonl --out my-report
```

The script streams `.jsonl` and `.ndjson` files and loads one JSON array at a time. For large orders, use JSON Lines. It uses temporary SQLite storage and checks all input rows before creating the output folder. Wait for the final counts before using the CSVs. When importing them into a spreadsheet, set IDs and references to text to preserve leading zeros. Formula-like labels receive a leading apostrophe.

**Already have a run ID?** You can download the dataset in Console. Alternatively, with `APIFY_TOKEN` set locally, the [download helper](../run-sync/run_sync.py) reads an existing run. Replace `RUN_ID` with the successful run's ID. Reuse the same folder to resume an interrupted download.

```sh
python ../run-sync/run_sync.py --read RUN_ID --save batch-1
python etimad_awards.py batch-1/items.jsonl --out batch-1-report
```

For a failed, aborted or timed-out run use the helper's `--recover` option with a separate folder and label the resulting `partial.jsonl` as incomplete. Downloading a saved dataset does not place another order.

## Get a free quote before ordering

1. Choose an agency and publication year in the [agency picker](https://datadmon.github.io/actors/saudi-etimad-tenders/#award-history), or open [quote.json](quote.json) for a joint search of two agencies in 2023 with a five-tender cap. The publication year can differ from the award year.
2. Paste the JSON into the Actor's Input tab. Check `estimateOnly` is the boolean `true`. Start the estimate and inspect `ESTIMATE` in the run's key-value store. The count can include rows outside the selected dates and previous deliveries. A quote returns no tender rows.
3. Only for a paid export, check the quoted price and set a maximum charge before changing `estimateOnly` to `false`. At the 28 December 2026 list price, five tenders with all five details cost at most $0.05 in events. The fee is $0.003 per tender and $0.007 per detail. Save the run ID and inspect `RUN-SUMMARY` for errors, gaps or missing details.
4. To continue, keep `onlyNew` enabled, use the same `stateName` and filters, and finish each run before starting the next. Changing the name can buy old rows again. Detail changes alone may be missed. An empty repeat does not establish complete historical coverage.

## How to interpret the numbers

A real search for طائرات on 8 December 2026 returned 72 distinct tender IDs and 367 bid rows. There were named winners on 69 tenders. Five agency and supplier pairs appeared on more than one award. These counts reflect one search. The downloadable sample uses invented records.

The reader accepts awarded-stage rows with numeric `statusId` 15, a positive integer `tenderId`, an agency label, and numeric SAR amounts when present. It compares the reference, publication date, agency, tender name, bid and award lines, and reported award total. It ignores export timestamps and line ordering. An ID with different facts is excluded from all totals, even if one copy is newer. Repeated lines in one tender remain visible, and each exact label counts at most once per tender in the pair file.

Arabic and Latin labels use Unicode NFC and normalized whitespace. Punctuation, diacritics, spelling and case remain significant. A name can refer to several companies or change between exports. Incomplete disclosures and name differences make these counts unsuitable for inferring a win rate or bidder eligibility.

Run the offline checks with `python -m unittest test_etimad_awards`.
