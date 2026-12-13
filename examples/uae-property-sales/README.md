# Dubai and Abu Dhabi property sales in one CSV

Compare sales by district, project and number of bedrooms across two UAE registers. The Python script combines the two JSON exports, excludes Dubai mortgages and gifts, and keeps the original date basis and source row. It runs locally with Python 3.10+ and the standard library.

## Try the sample offline

Download this folder, open a terminal in it and run

```bash
python uae_sales_one_table.py --dubai sample-dubai.json --abu-dhabi sample-abu.json --out sample-sales.csv
```

The five synthetic records produce **three sales**. The Dubai studio has zero bedrooms. The Abu Dhabi villa has a 50% share. One mortgage and one gift are excluded. No account or network connection is needed. Choose a fresh output name for each run.

## Try ten real sales per market

Open [Dubai property transactions](https://apify.com/data_daemon/dubai-property-transactions) and select **Input → JSON**. Use the sales filter to avoid paying for mortgages and gifts.

```json
{"fromDate":"2026-12-01","toDate":"2026-12-07","transactionGroup":"sales","maxItems":10,"estimateOnly":true}
```

Open [Abu Dhabi property transactions](https://apify.com/data_daemon/abu-dhabi-property-transactions) and use the same dates.

```json
{"fromDate":"2026-12-01","toDate":"2026-12-07","maxItems":10,"estimateOnly":true}
```

1. Run each quote and read the status message. The quote saves no sales. Dubai's source covers the current year. For a later year choose a completed week within that year in both inputs.
2. For the paid sample, set `estimateOnly` to `false`, keep `maxItems` at 10, and set a maximum charge of $0.05 on each run. At the December 2026 list price of $0.002 per sale, ten results cost $0.02 per market. Check the current quotes before you proceed.
3. Check the final run messages for errors or early stops. Record the actual row count shown in each dataset. Download **all rows and fields** as JSON or JSON Lines. Name the files `dubai.json` and `abu.json`. If both datasets show ten rows, run

```bash
python uae_sales_one_table.py --dubai dubai.json --dubai-rows 10 --abu-dhabi abu.json --abu-dhabi-rows 10 --out sales.csv
```

Replace each 10 with the corresponding dataset count before filtering out mortgages or gifts. The optional count checks catch short downloads, including JSON Lines files cut between records. If a count differs, download the original dataset again to avoid paying for another run. Matching counts cannot establish source completeness or detect a missing row replaced by a duplicate.

On 12 December 2026 UTC, both quotes recorded zero charge events. Each paid sample produced ten sales with ten result events. This small sample checks the import. A capped export can miss whole districts or price bands.

## Read the columns

| CSV field | Dubai Land Department | Abu Dhabi Real Estate Centre |
|---|---|---|
| `transactionDate`, `dateBasis` | Registration date | Sale application date |
| `municipality`, `district`, `community` | `area` fills district | All three are separate fields |
| `propertyClass`, `propertyTypeSource` | Unit / Flat becomes apartment. Hotel apartments stay separate. | Apartment, duplex and penthouse remain distinct. The original labels are retained. |
| `bedrooms` | Studio becomes 0 and 2 B/R becomes 2 | Reported count |
| `areaSqm` | Actual area | Sold area |
| `soldShare` | Unknown, left blank | 1 means a whole property. A smaller figure is a share sale. |
| `transactionValueAed`, `pricePerSqmAed` | Value and unit price from the export | Value and unit price from the export |
| `transactionNumber`, `sourceRow` | DLD number and original row position | Original row position only |

`emirate` and `sourceRow` together point back to the input files. Positions start at 1. The other columns are `project`, `offPlan` and `saleSequence` where available. Text beginning with a spreadsheet formula character gets a leading apostrophe in the CSV.

## Use the results carefully

- For an Abu Dhabi whole-property price comparison, filter to `soldShare = 1`. A blank share carries no information. Compare similar property classes, bedroom counts and off-plan status within each market. Leave missing prices per square metre blank.
- Check zero values separately before comparing prices. The October Abu Dhabi export had six whole-share records with a zero transaction value and seven records with a zero unit price. The CSV retains those source values.
- A transaction number can repeat in Dubai, and multiple Abu Dhabi units can share all public details. The script keeps each sale. Use one non-overlapping export per market and period. A row position is meaningful only within its file.
- Project names alone make unreliable links to a project register. Keep unmatched sales and inspect ambiguous names before aggregating.

**October 2026 check.** We ran the current export mappers on saved October source files. Of 17,562 Dubai rows, 4,629 were mortgages and 1,031 were gifts. The script kept 11,902 Dubai sale rows with 11,900 different transaction numbers, plus 3,046 Abu Dhabi sales including 14 partial shares. All 14,948 output rows matched their input positions.

Run `python -m unittest -v` in this folder to check the mapping and file validation.
