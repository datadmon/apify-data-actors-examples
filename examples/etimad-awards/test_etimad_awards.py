"""Offline checks for the Etimad buyer example."""
import csv
import json
import sqlite3
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

import etimad_awards as book


class TestAwards(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.tmp = Path(temp.name)
        self.out = self.tmp / "results"
        self.data = json.loads(Path(book.__file__).with_name("sample.json").read_bytes())
        self.first, self.split, self.missing, self.hidden = self.data

    def source(self, records, filename="input.json"):
        path = self.tmp / filename
        path.write_text(json.dumps(records, ensure_ascii=False), encoding="utf-8-sig")
        return path

    def results(self, name):
        with (self.out / (name + ".csv")).open(encoding="utf-8-sig", newline="") as f:
            return list(csv.DictReader(f))

    def test_repeat_exports_and_order_independent_disclosures(self):
        path = self.source(self.data)
        self.split["scrapedAt"] = "2026-12-28T10:00:00Z"
        self.split["awardedSuppliers"].reverse()
        self.split["bidders"].reverse()
        later = self.tmp / "later.jsonl"
        later.write_text("\n" + "\n".join(map(json.dumps, self.data)), encoding="utf-8-sig")
        counts = book.compare([path, later], self.out)
        self.assertEqual(counts, dict(inputRows=8, repeatedRows=4, conflictingIds=0, conflictingRows=0,
                                      tenders=4, bids=5, withNamedWinner=3, noNamedWinner=1,
                                      reconciledTenders=3, agencySupplierPairs=4, repeatAwardPairs=1))
        pairs = self.results("agency-suppliers")
        self.assertEqual((pairs[0]["bidTenders"], pairs[0]["awardedTenders"], pairs[0]["reconciledSar"]),
                         ("3", "2", "160.00"))
        self.assertEqual(pairs[0]["bidsWithoutNamedWinner"], "1")
        self.assertEqual(sum(int(x["awardsWithoutMatchingBid"]) for x in pairs), 1)
        self.assertEqual(sum(Decimal(x["reconciledSar"] or "0") for x in pairs), Decimal("212.34"))
        self.assertEqual(len(self.results("bids")), 5)
        self.assertEqual(len(self.results("winners")), 4)
        self.assertEqual(self.results("tenders")[0]["referenceNumber"], "0001")
        self.assertEqual(self.results("bids")[-1]["namedAsWinner"], "")
        self.assertEqual(self.results("conflicts"), [])

    def test_conflicts_exclude_every_copy_and_identify_the_source(self):
        first = self.source(self.data)
        self.first["bidders"][0]["offerSar"] = 10
        later = self.tmp / "next.ndjson"
        later.write_text("\n\n" + json.dumps(self.first), encoding="utf8")
        counts = book.compare([first, later, first], self.out)
        self.assertEqual((counts["conflictingIds"], counts["conflictingRows"], counts["tenders"]), (1, 3, 3))
        self.assertEqual(counts["inputRows"], counts["conflictingRows"] + counts["tenders"] + counts["repeatedRows"])
        self.assertFalse(any(x["tenderId"] == "9001" for x in self.results("bids")))
        self.assertEqual([(x["fileNumber"], x["rowNumber"]) for x in self.results("conflicts")],
                         [("1", "1"), ("2", "3"), ("3", "1")])

    def test_same_reference_number_does_not_merge_distinct_tenders(self):
        self.split["referenceNumber"] = self.first["referenceNumber"]
        self.assertEqual(book.compare([self.source(self.data)])["tenders"], 4)

    def test_one_unreconciled_award_blanks_the_pair_total(self):
        self.split["awardTotalSar"] = 99.99
        book.compare([self.source(self.data)], self.out)
        self.assertEqual(self.results("tenders")[1]["check"], "different total")
        pair = self.results("agency-suppliers")[0]
        self.assertEqual((pair["unpricedAwards"], pair["reconciledSar"]), ("1", ""))
        self.assertEqual(self.results("winners")[1]["awardSar"], "60.00")

    def test_multiple_bids_and_duplicate_winner_on_one_tender(self):
        self.first["bidders"].append(self.first["bidders"][0])
        self.first["biddersCount"] = 3
        self.first["awardedSuppliers"] *= 2
        self.first["awardTotalSar"] = 200
        stats = book.compare([self.source([self.first])], self.out)
        self.assertEqual((stats["bids"], stats["repeatAwardPairs"]), (3, 0))
        self.assertEqual(self.results("tenders")[0]["check"], "repeated winner name")
        pair = self.results("agency-suppliers")[0]
        self.assertEqual((pair["bidTenders"], pair["awardedTenders"], pair["reconciledSar"]), ("1", "1", ""))

    def test_absent_prices_and_zero_are_different(self):
        self.first["awardedSuppliers"][0]["awardSar"] = None
        self.hidden["awardTotalSar"] = 0
        self.hidden["awardedSuppliers"][0]["awardSar"] = 0
        book.compare([self.source([self.first, self.hidden])], self.out)
        tenders = self.results("tenders")
        self.assertEqual((tenders[0]["check"], tenders[0]["reconciledSar"]), ("missing amount", ""))
        self.assertEqual(tenders[1]["reconciledSar"], "0.00")

    def test_arabic_labels_remain_distinct_and_formula_text_is_inert(self):
        self.first["agency"] = "جهة   تجريبية"
        self.first["name"] = "\t\u200e=2+3"
        self.first["bidders"][0]["supplier"] = "المورّد"
        self.first["bidders"][1]["supplier"] = "المورد"
        self.first["awardedSuppliers"][0]["supplier"] = "  المورّد "
        book.compare([self.source([self.first])], self.out)
        tenders = self.results("tenders")
        self.assertEqual(tenders[0]["agency"], "جهة تجريبية")
        self.assertTrue(tenders[0]["name"].startswith("'"))
        self.assertEqual(len(self.results("agency-suppliers")), 2)
        self.assertEqual(sorted(row["namedAsWinner"] for row in self.results("bids")), ["0", "1"])
        for text in ["@test", "\n-2", "＝2", "+6", "\u200b\t@abc"]:
            self.assertEqual(book.cell(text), "'" + text)

    def test_missing_or_foreign_rows_fail_before_writing(self):
        for change in [{"tenderId": True}, {"tenderId": 0}, {"tenderId": 10**18}, {"statusId": 4},
                       {"statusId": None}, {"bidders": {}}, {"biddersCount": True}, {"biddersCount": 1},
                       {"awardedSuppliers": [None]}, {"awardedSupplier": "A", "awardedSuppliers": None},
                       {"agency": "\t"}, {"publishedDate": "2026-02-29"}, {"awardTotalSar": -1}]:
            with self.subTest(change=change), self.assertRaises(ValueError):
                book.compare([self.source([self.split, {**self.first, **change}])], self.out)
            self.assertFalse(self.out.exists())

    def test_bad_json_and_duplicate_keys(self):
        for text in ['{"tenderId":1,"tenderId":1}', '{"amount":NaN}', '{"value": -Infinity}', "x"]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                book.load(text)
        with self.assertRaisesRegex(ValueError, "array"):
            book.compare([self.source(self.first)])
        path = self.tmp / "incomplete.jsonl"
        path.write_text(json.dumps(self.split) + '\n{"tenderId":', encoding="utf8")
        with self.assertRaisesRegex(ValueError, "line 2"):
            book.compare([path], self.out)
        self.assertFalse(self.out.exists())

    def test_existing_directory_survives(self):
        self.out.mkdir()
        (self.out / "tenders.csv").write_text("old data", encoding="utf8")
        with self.assertRaisesRegex(ValueError, "new output"):
            book.compare([self.source(self.data)], self.out)
        self.assertEqual((self.out / "tenders.csv").read_text(), "old data")

    def test_empty_order_produces_headers(self):
        self.assertEqual(book.compare([self.source([])], self.out)["tenders"], 0)
        self.assertEqual(self.results("tenders"), [])
        self.assertEqual(len(list(self.out.iterdir())), 5)

    def test_exact_money(self):
        self.assertEqual(book.halalas(Decimal("1.20")), 120)
        self.assertEqual(book.sar(9007199254740993), "90071992547409.93")
        for bad in [True, "1.20", 1.2, -1, Decimal("0.001"), Decimal("2.300000000000000000000000000001")]:
            with self.assertRaises(ValueError):
                book.halalas(bad)
        with sqlite3.connect(":memory:") as db:
            db.create_aggregate("group_sar", 1, book.TotalSar)
            amount = db.execute("WITH a(v) AS (VALUES (9000000000000000000), (9000000000000000000)) "
                                "SELECT group_sar(v) FROM a").fetchone()[0]
            self.assertEqual(amount, "180000000000000000.00")


if __name__ == "__main__":
    unittest.main()
