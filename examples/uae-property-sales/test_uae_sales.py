"""Run with python -m unittest -v from this folder. No paid requests."""
import csv
from contextlib import redirect_stderr
import io
import json
from pathlib import Path
import tempfile
import unittest

import uae_sales_one_table as api

HERE = Path(__file__).resolve().parent
DX = api.read_items(HERE / "sample-dubai.json")
AD = api.read_items(HERE / "sample-abu.json")


class MappingTests(unittest.TestCase):
    def test_members_and_dates(self):
        rows, stats = api.merge(DX, AD)
        self.assertEqual(len(rows), 3)
        self.assertEqual(stats["excludedDubaiNonSales"], 2)
        self.assertEqual(stats["partialAbuDhabiSales"], 1)
        self.assertEqual([r["dateBasis"] for r in rows], ["ADREC sale application", "DLD registration", "ADREC sale application"])
        self.assertEqual([r["bedrooms"] for r in rows], [2, 0, 3])
        self.assertEqual([r["areaSqm"] for r in rows], [100, 45, 75])
        self.assertEqual([r["soldShare"] for r in rows], [1, None, .5])
        self.assertEqual([r["propertyClass"] for r in rows], ["apartment", "apartment", "villa"])
        self.assertEqual([r["sourceRow"] for r in rows], [1, 1, 2])
        self.assertEqual(set(rows[0]), set(api.COLUMNS))

    def test_keep_equal_rows_and_repeated_numbers(self):
        rows, _ = api.merge([DX[0], dict(DX[0], rooms="2 B/R")], [AD[0], AD[0]])
        self.assertEqual(len(rows), 4)
        self.assertEqual(rows[-1]["bedrooms"], 2)
        self.assertEqual(len({(r["emirate"], r["sourceRow"]) for r in rows}), 4)

    def test_no_guess_for_missing_values(self):
        row, _ = api.merge([], [dict(AD[0], soldAreaSqm=None, pricePerSqmAed=None, soldShare=None)])
        self.assertIsNone(row[0]["soldShare"])
        self.assertIsNone(row[0]["pricePerSqmAed"])
        self.assertIsNone(api.dubai_bedrooms("Office"))
        self.assertEqual(api.category(api.DUBAI, dict(DX[0], propertySubType="Hotel Apartment"))[0], "hotel_apartment")

    def test_swapped_files_and_broken_records(self):
        for a,b in [(AD, DX), ([], DX), ([{"error": "Invalid input"}], []),
                    ([dict(DX[0], group="Unknown")], []), ([dict(DX[0], transactionDate="2026-02-30")], []),
                    ([], [dict(AD[0], transactionValueAed=False)]), ([], [dict(AD[0], pricePerSqmAed=float("nan"))])]:
            with self.subTest(a=a, b=b), self.assertRaises(ValueError):
                api.merge(a, b)
        self.assertEqual(api.merge([], []), ([], {}))

    def test_download_counts_before_filtering(self):
        with tempfile.TemporaryDirectory() as tempdir:
            folder = Path(tempdir)
            dx, ad, dest = folder / "dx.json", folder / "ad.jsonl", folder / "data.csv"
            dx.write_text(json.dumps(DX), encoding="utf-8")
            ad.write_text(json.dumps(AD[0]) + "\n", encoding="utf-8")
            args = ["--dubai", str(dx), "--abu-dhabi", str(ad), "--out", str(dest)]
            for counts, message in [
                (["--dubai-rows", "3", "--abu-dhabi-rows", "2"], "ad.jsonl row count is 1, expected 2"),
                (["--dubai-rows", "2"], "dx.json row count is 3, expected 2"),
            ]:
                errors = io.StringIO()
                with self.subTest(counts=counts), redirect_stderr(errors), self.assertRaises(SystemExit):
                    api.main(args + counts)
                self.assertIn(message, errors.getvalue())
                self.assertFalse(dest.exists())
            ad.write_text("[]", encoding="utf-8")
            with redirect_stderr(io.StringIO()):
                self.assertEqual(api.main(args + ["--dubai-rows", "3", "--abu-dhabi-rows", "0"]), 0)
            with dest.open(encoding="utf-8-sig", newline="") as stream:
                self.assertEqual(len(list(csv.DictReader(stream))), 1)

    def test_files_and_overwrite_guard(self):
        with tempfile.TemporaryDirectory() as tempdir, redirect_stderr(io.StringIO()):
            folder = Path(tempdir)
            dx, ad, dest = folder / "dx.json", folder / "ad.jsonl", folder / "data.csv"
            dx.write_text("  " + json.dumps(DX), encoding="utf-8-sig")
            ad.write_text("\n".join(json.dumps(dict(r, project="=1+2")) for r in AD), encoding="utf-8")
            args = ["--dubai", str(dx), "--abu-dhabi", str(ad), "--out", str(dest)]
            self.assertEqual(api.main(args), 0)
            with dest.open(encoding="utf-8-sig", newline="") as stream:
                rows = list(csv.DictReader(stream))
            self.assertEqual(len(rows), 3)
            self.assertEqual(rows[0]["project"], "'=1+2")
            self.assertEqual(rows[1]["bedrooms"], "0")
            self.assertEqual(rows[1]["soldShare"], "")
            with self.assertRaises(SystemExit):
                api.main(args)
            dx.write_text("", encoding="utf-8")
            with self.assertRaises(ValueError):
                api.read_items(dx)


if __name__ == "__main__":
    unittest.main()
