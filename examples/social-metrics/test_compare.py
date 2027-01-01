"""Exercise this example with python -m unittest discover -s examples/social-metrics."""
import contextlib
import csv
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import compare

A = "2026-12-29T12:00:00Z"
B = "2026-12-29T12:05:00Z"
LARGE = "7501234567890123456"


def post(code="P1", when=A, **counts):
    return {"code": code, "observedAt": when, **counts}


def video(key=LARGE, when=A, **counts):
    return {"type": "video", "id": key, "scrapedAt": when, **counts}


def report(a, b):
    return compare.compare(a, b)[0]["groups"]


class TestExports(unittest.TestCase):
    def test_original_samples(self):
        expected = {"tiktok": ("tiktok-video", 20, {"plays": 2000, "likes": 300, "comments": -19,
                                                   "shares": 17, "saves": 33}),
                    "instagram": ("instagram-profile", 36, {"followersCount": 0, "postsCount": 0}),
                    "threads": ("threads-post", 8, {"likes": 19, "replies": 2, "quotes": 0, "reposts": 0})}
        for platform, (name, n, changes) in expected.items():
            pair = [compare.load(HERE / "samples" / (platform + "-" + s + ".json"))
                    for s in ("earlier", "later")]
            with self.subTest(platform=platform):
                group = report(*pair)[name]
                self.assertEqual(group["matched"], n)
                self.assertEqual({k: d["delta"] for k, d in group["metrics"].items()}, changes)
                self.assertTrue(all(d["comparable"] == n for d in group["metrics"].values()))

    def test_only_shared_keys_contribute(self):
        early = [post("a", likes=9), post("b", likes=2000), post("c", likes=23)]
        late = [post("a", B, likes=6), post("c", B, likes=23), post("d", B, likes=9000)]
        g = report(early, late)["threads-post"]
        self.assertEqual((g["matched"], g["earlierOnly"], g["laterOnly"]), (2, 1, 1))
        x = g["metrics"]["likes"]
        self.assertEqual((x["earlier"], x["later"], x["delta"], x["unchanged"]), (32, 29, -3, 1))

    def test_hidden_is_unknown_even_if_numeric_and_zero_is_real(self):
        a = [post("a", likes=7, replies=0), post("b", likes=17, replies=None)]
        b = [post("a", B, likes=0, likesHidden=True, replies=3),
             post("b", B, likes="0", likesHidden="false", replies=0)]
        m = report(a, b)["threads-post"]["metrics"]
        self.assertEqual(m["likes"]["delta"], -17)
        self.assertEqual(m["likes"]["missing"], 1)
        self.assertEqual(m["replies"]["delta"], 3)
        self.assertEqual(m["quotes"]["delta"], None)
        self.assertEqual(m["quotes"]["missing"], 2)

    def test_no_match_is_not_zero_change(self):
        m = report([post(likes=7)], [])["threads-post"]
        self.assertEqual(m["matched"], 0)
        self.assertIsNone(m["metrics"]["likes"]["delta"])
        self.assertEqual(m["metrics"]["likes"]["missing"], 0)
        with self.assertRaises(ValueError):
            report([], [])

    def test_duplicate_export_rows_do_not_multiply_metrics(self):
        a = video(plays=90)
        r, rows = compare.compare([a, {**a, "description": "text"}], [video(when=B, plays=111)])
        self.assertEqual(r["duplicateRows"]["earlier"], 1)
        self.assertEqual(rows[0][-1], 21)
        with self.assertRaisesRegex(ValueError, "Conflicting"):
            report([a, video(plays=91)], [])

    def test_layers_are_separate(self):
        profile = {"type": "profile", "profileId": LARGE, "scrapedAt": A, "followers": 3}
        early = [video(plays=10, authorFollowers=3), profile]
        late = [video(when=B, plays=12, authorFollowers=5), {**profile, "scrapedAt": B, "followers": 5}]
        pair = report(early, late)
        self.assertEqual(pair["tiktok-profile"]["metrics"]["followers"]["delta"], 2)
        self.assertNotIn("authorFollowers", pair["tiktok-video"]["metrics"])
        with self.assertRaisesRegex(ValueError, "one platform"):
            report(early, [post(when=B)])

    def test_bad_time_or_reversed_files(self):
        for time in ("", A, "2026-12-29T12:00:00", "2026-12-29T12:50:00+01:00"):
            with self.subTest(time=time), self.assertRaises(ValueError):
                report([post()], [post(when=time)])

    def test_unreliable_identifiers_and_values(self):
        for row in [video(None), video(True), video(1.3e15), video("7.77E18"),
                    post("=SUM(1)"), post(likes=False), post(likes=-2), post(likes="1k"), {}]:
            with self.subTest(row=row), self.assertRaises(ValueError):
                report([row], [])

    def test_csv_jsonl_cli_and_non_destructive_output(self):
        with tempfile.TemporaryDirectory() as folder:
            folder = Path(folder)
            early = folder / "a.csv"
            late = folder / "b.jsonl"
            target = folder / "changes.csv"
            early.write_text("type,id,scrapedAt,plays\nvideo," + LARGE + "," + A + ",601\n", encoding="utf-8-sig")
            late.write_text(json.dumps(video(when=B, plays=603)) + "\n", encoding="utf-8")
            args = [str(early), str(late), "--csv", str(target)]
            result = subprocess.run([sys.executable, str(HERE / "compare.py"), *args],
                                    check=True, capture_output=True, text=True)
            self.assertEqual(json.loads(result.stdout)["groups"]["tiktok-video"]["matched"], 1)
            with target.open(encoding="utf-8-sig", newline="") as f:
                changes = list(csv.DictReader(f))
            self.assertEqual(changes[0]["entity"], "tiktok-video:" + LARGE)
            self.assertEqual(changes[0]["delta"], "2")
            self.assertEqual(changes[1]["delta"], "")
            original = target.read_bytes()
            with contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(compare.main(args), 2)
            self.assertEqual(original, target.read_bytes())

    def test_malformed_export(self):
        with tempfile.TemporaryDirectory() as folder:
            for name, content in [("double.csv", "id,id\n10,11\n"),
                                  ("broken.json", "{}"), ("blank.jsonl", "null\n")]:
                p = Path(folder) / name
                p.write_text(content, encoding="utf-8")
                with self.assertRaises(ValueError):
                    compare.load(p)


if __name__ == "__main__":
    unittest.main()
