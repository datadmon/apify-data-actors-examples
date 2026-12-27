import json
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory
import unittest

import nse_filings as nse


def quote():
    return dict(exact=True, complete=True, upperBound=False, errors=[], unitPriceUsd=0.00425,
                reports=[dict(report="announcements", exact=True, upperBound=False, estimatedRows=181786, rowsWithMaxItems=1)],
                filters=dict(reports=["announcements"]), estimatedRows=181786, maxItemsNow=1,
                estimatedRowsWithMaxItems=1, estimatedCostUsd=772.5905, estimatedCostWithMaxItemsUsd=0.00425)


class QuoteTest(unittest.TestCase):
    def test_ceilings(self):
        result = nse.cost(quote())
        self.assertEqual(result["without_row_limit"], dict(rows=181786, event_usd="772.5905", limit_usd="772.60"))
        self.assertEqual(result["with_current_maxItems"], dict(rows=1, event_usd="0.00425", limit_usd="0.01"))

    def test_older_quotes(self):
        data = quote()
        del data["complete"]
        data["estimatedCostWithMaxItemsUsd"] = 0.0043
        self.assertEqual(nse.cost(data)["with_current_maxItems"]["event_usd"], "0.00425")

    def test_two_reports(self):
        data = quote()
        data["filters"]["reports"].append("financialResults")
        data["reports"].append(dict(report="financialResults", exact=True, upperBound=False, estimatedRows=2, rowsWithMaxItems=1))
        data.update(estimatedRows=181788, estimatedCostUsd=772.599, estimatedRowsWithMaxItems=2, estimatedCostWithMaxItemsUsd=0.0085)
        self.assertEqual(nse.cost(data)["with_current_maxItems"]["rows"], 2)

    def test_bad_quote(self):
        for edit in [dict(complete=False), dict(reports=[]), dict(upperBound=True), dict(exact=False),
                     dict(errors=["partial"]), dict(unitPriceUsd=0), dict(unitPriceUsd=float("nan")),
                     dict(estimatedRows=True), dict(estimatedRows=0), dict(maxItemsNow=-1),
                     dict(maxItemsNow=2), dict(estimatedCostUsd=772.59), dict(estimatedRowsWithMaxItems=5),
                     dict(filters={"reports":["announcements","financialResults"]})]:
            with self.subTest(edit=edit), self.assertRaises(ValueError):
                nse.cost({**quote(), **edit})


class LoadTest(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "data.jsonl"
        self.rows = json.loads(nse.SAMPLE.read_text(encoding="utf-8"))

    def write(self, rows):
        self.path.write_text("\n".join(json.dumps(r) for r in rows)+"\n", encoding="utf-8-sig")
        return self.path

    def test_both_bases(self):
        self.assertEqual(nse.load(self.db,[nse.SAMPLE])["distinct_filings"],4)
        amounts = list(self.db.execute("SELECT basis,net_profit,eps_basic FROM nse_filings WHERE symbol='IL&FSENGG' ORDER BY basis"))
        self.assertEqual(amounts,[("Consolidated","-72685000","-0.55"),("Standalone","-72897000","-0.56")])

    def test_metadata_and_order(self):
        rows = [{**dict(reversed(list(r.items()))), "scrapedAt":"2026-12-26","changeType":"new","id":int(r["id"])} for r in self.rows]
        r = nse.load(self.db,[nse.SAMPLE,self.write(rows)])
        self.assertEqual(r,dict(read=8,new_versions=4,unchanged=4,distinct_filings=4,ids_with_multiple_versions=0))

    def test_conflict_and_different_report(self):
        a,_,b,_ = self.rows
        rows = [a, {**b,"id":a["id"]}, {**a,"category":"corrected"}]
        r = nse.load(self.db,[self.write(rows)])
        self.assertEqual(r["ids_with_multiple_versions"],1)
        self.assertEqual(r["distinct_filings"],2)
        self.assertEqual(r["new_versions"],3)
        self.assertEqual(nse.load(self.db,[self.path])["unchanged"],3)

    def test_missing_value_and_zero_differ(self):
        r = {**self.rows[2],"revenue":0,"epsBasic":None}
        nse.load(self.db,[self.write([r])])
        self.assertEqual(self.db.execute("SELECT revenue,eps_basic FROM nse_filings").fetchone(),("0",None))

    def test_invalid_row_rolls_back_the_batch(self):
        nse.load(self.db,[self.write([self.rows[0]])])
        for edit in [dict(exchange="BSE"),dict(reportType="insiderTrading"),dict(date="2026-02-29"),
                     dict(id=None),dict(netProfit="1,000"),dict(epsBasic=True),dict(revenue=float("nan"))]:
            with self.subTest(edit=edit), self.assertRaises(ValueError):
                nse.load(self.db,[nse.SAMPLE,self.write([{**self.rows[1],**edit}])])
            self.assertEqual(self.db.execute("SELECT count(*) FROM nse_filings").fetchone()[0],1)

    def test_truncated_export_is_atomic(self):
        self.write(self.rows)
        with self.path.open("a", encoding="utf8") as f:
            f.write('{"exchange":')
        with self.assertRaises(ValueError):
            nse.load(self.db,[self.path])
        self.assertEqual(self.db.execute("SELECT count(*) FROM sqlite_master").fetchone()[0],0)

    def test_whole_records_missing_roll_back_all_files(self):
        nse.load(self.db,[self.write([self.rows[0]])])
        # Both files parse. A short second file must not leave the first one's other rows behind.
        with self.assertRaisesRegex(ValueError, "expected 4 rows, read 3"):
            nse.load(self.db,[nse.SAMPLE,self.write(self.rows[:3])],expected_rows=[4,4])
        self.assertEqual(self.db.execute("SELECT count(*) FROM nse_filings").fetchone()[0],1)

    def test_file_counts_are_checked_before_deduplication(self):
        result = nse.load(self.db,[nse.SAMPLE,self.write(self.rows[:2])],expected_rows=[4,2])
        self.assertEqual((result["read"],result["unchanged"]),(6,2))
        self.assertEqual(nse.load(self.db,[self.write([])],expected_rows=[0])["read"],0)
        with self.assertRaisesRegex(ValueError, "expected 3 rows, read 4"):
            nse.load(self.db,[nse.SAMPLE],expected_rows=[3])

    def test_count_for_each_file(self):
        for counts in [[],[-1],[True],[0.5],[4,4]]:
            with self.subTest(counts=counts), self.assertRaises(ValueError):
                nse.load(self.db,[nse.SAMPLE],expected_rows=counts)
        self.assertEqual(self.db.execute("SELECT count(*) FROM sqlite_master").fetchone()[0],0)

    def test_leave_other_databases_alone(self):
        self.db.execute("CREATE TABLE other (name TEXT)")
        with self.assertRaises(ValueError):
            nse.load(self.db,[nse.SAMPLE])
        self.assertEqual(list(self.db.execute("SELECT name FROM sqlite_master")),[("other",)])


if __name__=="__main__":
    unittest.main()
