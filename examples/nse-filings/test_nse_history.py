"""Run python -m unittest test_nse_history.py. The simulated provider never opens a connection."""
from contextlib import redirect_stdout, redirect_stderr
from io import StringIO
import json
import os
import sys
from unittest.mock import patch
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace as Obj
import unittest

import nse_history as h


class Simulated:
    def __init__(self):
        self.count = 3
        self.runs, self.stores, self.datasets = {}, {}, {}
        self.calls, self.orders = [], []
        self.lose_reply = False
        self.corrupt = None
        self.rate = Decimal("0.00425")

    def actor(self, key):
        assert key == h.ACTOR
        return self

    def start(self, *, run_input, max_total_charge_usd, build, wait_for_finish, restart_on_error, timeout_secs):
        rid = str(len(self.runs) + 1).zfill(17)
        self.calls.append(rid)
        assert wait_for_finish == 0 and not restart_on_error and timeout_secs == 3600
        body = dict(run_input)
        assert body["reports"] == ["announcements"] and body["segments"] == ["equities"]
        a, b = body["fromDate"], body["toDate"]
        n = self.count
        label = h.dates(a, b)
        status = "Quote"
        at = {"INPUT": body}
        events = {}
        if body["estimateOnly"]:
            assert max_total_charge_usd == 0 and build == "latest" and body["maxItems"] == 0
            at["ESTIMATE"] = {
                "complete":True, "estimatedRows":n, "exact":True, "upperBound":False, "errors":[],
                "filters":{"reports":["announcements"]}, "unitPriceUsd":float(self.rate),
                "estimatedCostUsd":float(self.rate*n), "estimatedCostWithMaxItemsUsd":float(self.rate*n),
                "maxItemsNow":0, "estimatedRowsWithMaxItems":n,
                "reports":[{"report":"announcements", "range":label, "estimatedRows":n,
                            "rowsWithMaxItems":n, "exact":True, "upperBound":False}]
            }
        else:
            assert build == "0.1.38" and body["maxItems"] == n
            self.orders.append(rid)
            events = {"filing":n}
            status = "Saved " + f"{n:,}" + (" announcement" if n == 1 else " announcements") + f" ({label})."
            self.datasets[rid] = [dict(reportType="announcements", id=a + str(i), date=a,
                                       exchange="NSE", segment="equities", symbol="ABC") for i in range(n)]
        self.stores[rid] = at
        self.runs[rid] = {"actId":h.ACTOR, "buildNumber":"0.1.38", "id":rid,
                          "defaultKeyValueStoreId":rid, "defaultDatasetId":rid, "status":"SUCCEEDED",
                          "statusMessage":status, "chargedEventCounts":events,
                          "options":{"maxTotalChargeUsd":str(max_total_charge_usd)}}
        if self.lose_reply and not body["estimateOnly"]:
            raise TimeoutError("Lost the POST response")
        return {"id": rid}

    def run(self, key):
        return Obj(wait_for_finish=lambda wait_secs:self.runs[key])

    def key_value_store(self, key):
        return Obj(get_record=lambda name:{"value":self.stores[key][name]})

    def dataset(self, key):
        data = self.datasets[key]
        def page(offset, limit, clean):
            assert not clean
            items = data[offset:offset+min(limit, 2)]
            if self.corrupt == "short" and offset > 0:
                items = []
            if self.corrupt == "duplicate" and offset > 0:
                items = [data[0]]
            if self.corrupt in ("exchange", "segment", "date", "reportType", "id"):
                items = [dict(item, **{self.corrupt: ""}) for item in items]
            return Obj(items=items, count=len(items), total=len(data),
                       offset=offset if self.corrupt != "offset" else 1)
        def meta():
            return dict(id=key, actRunId=key if self.corrupt != "link" else "different", itemCount=len(data))
        return Obj(get=meta, list_items=page)


class Tests(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.folder = Path(self.temp.name) / "data"
        self.client = Simulated()

    def quote(self, end="2026-02-01"):
        return h.quote(self.client, self.folder, "2026-01-02", end)

    def buy(self, maximum="0.04"):
        return h.execute(self.client, self.folder, maximum=maximum)

    def test_preview_and_windows(self):
        parts = list(h.windows("2026-01-01", "2026-12-25"))
        self.assertEqual(len(parts), 14)
        self.assertEqual(parts[4:6], [("2026-05-01", "2026-05-15"), ("2026-05-16", "2026-05-31")])
        self.assertEqual(parts[-1], ("2026-12-01", "2026-12-25"))
        for (_, previous), (next_date, _) in zip(parts, parts[1:]):
            self.assertEqual(h.date.fromisoformat(next_date) - h.date.fromisoformat(previous), h.timedelta(days=1))
        self.assertEqual(h.request(*parts[0])["estimateOnly"], True)
        self.assertEqual(list(h.windows("2024-02-29", "2024-03-01"))[0], ("2024-02-29", "2024-02-29"))
        with self.assertRaises(ValueError):
            list(h.windows("2026-05-30", "2026-05-01"))

    def test_per_window_rounding_and_hard_total(self):
        q = self.quote()
        self.assertEqual(q["combined_limits_usd"], "0.04")
        self.assertEqual(q["rows"], 6)
        self.assertEqual(q["windows"][0]["event_usd"], "0.01275")
        for cap in ("0.03", "-1", "NaN", "Infinity", "0.041"):
            with self.assertRaises(ValueError):
                self.buy(cap)
        self.assertEqual(len(self.client.calls), 2)
        self.assertEqual(self.client.orders, [])

    def test_quote_never_overwrites_a_folder(self):
        self.quote()
        with self.assertRaises(FileExistsError):
            self.quote()
        self.assertEqual(len(self.client.calls), 2)

    def test_collect_never_starts_an_order(self):
        self.quote()
        result = h.execute(self.client, self.folder)
        self.assertEqual(result["unstarted_windows"], ["2026-01-02", "2026-02-01"])
        self.assertEqual(self.client.orders, [])

    def test_success_repeat_and_lost_local_file(self):
        self.quote()
        result = self.buy()
        self.assertEqual(result["database"]["new_versions"], 6)
        self.assertEqual(result["unstarted_windows"], [])
        self.assertEqual(self.buy()["database"]["unchanged"], 6)
        (self.folder / "2026-01-02.jsonl").write_text("truncated", encoding="utf8")
        self.assertEqual(h.execute(self.client, self.folder)["downloaded_rows"], 6)
        self.assertEqual(len(self.client.orders), 2)

    def test_ambiguous_post_requires_known_id(self):
        self.quote()
        self.client.lose_reply = True
        with self.assertRaises(TimeoutError):
            self.buy()
        with self.assertRaisesRegex(ValueError, "Attach"):
            self.buy()
        self.assertEqual(len(self.client.orders), 1)
        self.client.lose_reply = False
        with self.assertRaises(ValueError):
            h.execute(self.client, self.folder, attach=("2026-01-02", self.client.calls[0]))
        out = h.execute(self.client, self.folder, attach=("2026-01-02", self.client.orders[0]))
        self.assertEqual(out["unstarted_windows"], ["2026-02-01"])
        self.assertEqual(out["downloaded_rows"], 3)
        self.assertEqual(self.buy()["downloaded_rows"], 6)
        self.assertEqual(len(self.client.orders), 2)

    def test_one_row_and_empty(self):
        self.client.count = 1
        self.quote("2026-01-02")
        self.assertEqual(self.buy("0.01")["downloaded_rows"], 1)
        self.folder = Path(self.temp.name) / "empty"
        self.client.count = 0
        self.quote()
        self.assertEqual(self.buy()["downloaded_rows"], 0)
        self.assertEqual(len(self.client.orders), 1)

    def test_reject_unconfirmed_later_quote_before_first_order(self):
        self.quote()
        late = self.client.calls[-1]
        quote = self.client.stores[late]["ESTIMATE"]
        quote["exact"] = False
        with self.assertRaises(ValueError):
            self.buy()
        self.assertEqual(self.client.orders, [])
        self.assertFalse((self.folder / "approved.json").exists())

    def test_disagreeing_price_in_later_window_blocks_all(self):
        self.quote()
        late = self.client.stores[self.client.calls[-1]]["ESTIMATE"]
        late.update(unitPriceUsd=0.005, estimatedCostUsd=0.015, estimatedCostWithMaxItemsUsd=0.015)
        with self.assertRaisesRegex(h.OrderError, "differs"):
            self.buy()
        self.assertEqual(self.client.orders, [])

    def test_missing_receipts_block_reorder_for_an_earlier_window(self):
        self.quote()
        self.buy()
        for name in ("2026-01-02.pending", "2026-01-02.run", "2026-01-02.done", "2026-01-02.jsonl"):
            (self.folder / name).unlink()
        with self.assertRaisesRegex(h.OrderError, "Incomplete"):
            self.buy()
        self.assertEqual(len(self.client.orders), 2)

    def test_stray_late_receipt_blocks_first_purchase(self):
        self.quote()
        for suffix in ("done", "run", "pending", "jsonl"):
            path = self.folder / ("2026-02-01." + suffix)
            h.save_once(path, {})
            with self.assertRaises(h.OrderError):
                self.buy()
            self.assertEqual(self.client.orders, [])
            path.unlink()

    def cli(self, *args, error=False):
        def client(token, max_retries):
            self.assertEqual(max_retries, 0)
            self.assertEqual(token, "example-only")
            return self.client
        out, err = StringIO(), StringIO()
        with patch.dict(os.environ, {"APIFY_TOKEN":"example-only"}), \
                patch.dict(sys.modules, {"apify_client":Obj(ApifyClient=client)}), \
                patch.object(sys, "argv", ["nse_history.py", *map(str, args)]), \
                redirect_stdout(out), redirect_stderr(err):
            if not error:
                h.main()
                return json.loads(out.getvalue())
            with self.assertRaises(SystemExit) as raised:
                h.main()
            self.assertNotEqual(raised.exception.code, 0)
            self.assertNotIn("example-only", err.getvalue())
            return err.getvalue()

    def test_commands_in_order(self):
        dates = ["2026-01-02", "2026-02-01"]
        self.assertEqual(len(self.cli("preview", *dates)), 2)
        q = self.cli("quote", self.folder, *dates)
        self.assertEqual(self.cli("show", self.folder), q)
        self.assertEqual(self.cli("collect", self.folder)["downloaded_rows"], 0)
        self.cli("buy", self.folder, error=True)
        self.cli("buy", self.folder, "--max-total-usd", "0.03", error=True)
        self.assertEqual(len(self.client.orders), 0)
        self.assertEqual(self.cli("buy", self.folder, "--max-total-usd", "0.04")["downloaded_rows"], 6)
        self.assertEqual(self.cli("collect", self.folder)["database"]["unchanged"], 6)
        self.assertEqual(len(self.client.orders), 2)

    def test_cli_hides_provider_errors(self):
        with patch.object(self.client, "start", side_effect=ValueError("example-only")):
            self.cli("quote", self.folder, "2026-01-02", "2026-01-02", error=True)

    def test_detect_changed_dates_and_counts(self):
        self.quote()
        target = self.folder / "quotes.json"
        old = h.read(target)
        for key, value in [("first", "2026-01-03"), ("last","2026-02-02"), ("records",old["records"][:1])]:
            target.write_text(json.dumps({**old, key:value}), encoding="utf8")
            with self.assertRaises(ValueError):
                self.buy()
        self.assertEqual(self.client.orders, [])

    def test_failed_data_never_starts_next_or_buys_again(self):
        self.quote()
        for field in ("offset", "short", "link", "exchange", "segment", "date", "id", "reportType", "duplicate"):
            self.client.corrupt = field
            with self.subTest(field=field), self.assertRaises(ValueError):
                self.buy()
            self.assertEqual(len(self.client.orders), 1)
            self.assertFalse((self.folder / "2026-01-02.jsonl").exists())
        self.client.corrupt = None
        self.assertEqual(self.buy()["downloaded_rows"], 6)
        self.assertEqual(len(self.client.orders), 2)

    def test_incomplete_run_is_never_bought_again(self):
        self.quote()
        self.client.corrupt = "link"
        with self.assertRaises(ValueError):
            self.buy()
        self.client.corrupt = None
        run = self.client.runs[self.client.orders[0]]
        original = dict(run)
        for change in ({"status":"FAILED"}, {"actId":"wrong"}, {"statusMessage":"Stopped early"},
                       {"buildNumber":"wrong"}, {"chargedEventCounts":{"filing":1}},
                       {"options":{"maxTotalChargeUsd":1}}):
            run.update(change)
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.buy()
            run.update(original)
            self.assertEqual(len(self.client.orders), 1)
        self.assertEqual(self.buy()["database"]["distinct_filings"], 6)

    def stopped_order(self, missing_reply=False):
        self.quote()
        self.client.lose_reply = missing_reply
        self.client.corrupt = "link"
        with self.assertRaises(TimeoutError if missing_reply else h.OrderError):
            self.buy()
        self.client.corrupt = None
        rid = self.client.orders[0]
        run = self.client.runs[rid]
        run.update(options={"maxTotalChargeUsd":"0.01"}, chargedEventCounts={"filing":2},
                   statusMessage="Saved 2 announcements. Stopped early: the run reached its maximum charge limit.")
        self.client.datasets[rid] = self.client.datasets[rid][:2]
        return rid

    def recover(self, rid):
        return h.recover_partial(self.client, self.folder, "2026-01-02", rid)

    def test_partial_is_isolated_repeatable_and_never_reorders(self):
        rid = self.stopped_order()
        attempts = list(self.client.calls)
        before = {f.name:f.read_bytes() for f in self.folder.iterdir()}
        for method in (lambda: h.execute(self.client, self.folder), self.buy):
            with self.assertRaises(h.OrderError):
                method()
        note = self.recover(rid)
        self.assertIs(note["complete"], False)
        self.assertEqual((note["quoted_rows"],note["recovered_rows"]), (3,2))
        self.assertEqual((note["requested_limit_usd"],note["effective_limit_usd"]), ("0.02","0.01"))
        path = self.folder / note["file"]
        self.assertEqual(h.digest(path), note["sha256"])
        self.assertEqual([json.loads(x) for x in path.read_text().splitlines()],self.client.datasets[rid])
        self.assertEqual(h.read(path.with_name("receipt.json")),note)
        self.assertEqual(self.recover(rid), note)
        with self.assertRaises(h.OrderError):
            self.buy()
        self.assertEqual({f.name:f.read_bytes() for f in self.folder.iterdir() if f.is_file()},before)
        self.assertEqual(self.client.calls,attempts)
        self.assertEqual(self.client.orders,[rid])

    def test_partial_can_use_a_confirmed_run_after_a_lost_response_without_attaching_it(self):
        rid = self.stopped_order(missing_reply=True)
        run = self.client.runs[rid]
        for status in ("FAILED","ABORTED","TIMED-OUT"):
            run["status"] = status
            if status == "FAILED":
                self.assertEqual(self.recover(rid)["status"], status)
            else:
                with self.assertRaisesRegex(h.OrderError, "Existing recovery differs"):
                    self.recover(rid)
        self.assertFalse((self.folder / "2026-01-02.run").exists())
        with self.assertRaises(h.OrderError):
            self.buy()
        self.assertEqual(self.client.orders,[rid])

    def test_partial_rejects_changed_identity_input_build_limits_and_unsettled_counts(self):
        rid = self.stopped_order()
        run = self.client.runs[rid]
        for key, values in {"status":["RUNNING","READY","TIMING-OUT"], "id":["other"], "actId":["wrong"],
                            "buildNumber":["0.1.39"], "options":[{},{"maxTotalChargeUsd":0},
                               {"maxTotalChargeUsd":-1},{"maxTotalChargeUsd":0.03}],
                            "chargedEventCounts":[{},{"filing":True},{"filing":4},{"filing":0},
                               {"filing":1},{"filing":2,"other":1}]}.items():
            prior = run[key]
            for value in values:
                run[key] = value
                with self.subTest(key=key,value=value), self.assertRaises(h.OrderError):
                    self.recover(rid)
            run[key] = prior
        for wrong in ["../escape", "a"*17]:
            with self.assertRaises(h.OrderError):
                self.recover(wrong)
        for date in ["../escape", "2026-02-01"]:
            with self.assertRaises(h.OrderError):
                h.recover_partial(self.client, self.folder, date, rid)
        self.client.stores[rid]["INPUT"]["onlyNew"] = True
        with self.assertRaises(h.OrderError):
            self.recover(rid)
        self.assertFalse(list(self.folder.rglob("*.jsonl")))
        self.assertEqual(self.client.orders,[rid])

    def test_partial_refuses_corrupt_or_short_pages_and_never_overwrites_a_local_copy(self):
        rid = self.stopped_order()
        for bad in ("link", "offset", "date", "exchange", "reportType", "segment", "id"):
            self.client.corrupt = bad
            with self.subTest(bad=bad), self.assertRaises(h.OrderError):
                self.recover(rid)
        self.client.corrupt = None
        self.client.datasets[rid][1]["id"] = self.client.datasets[rid][0]["id"]
        with self.assertRaises(h.OrderError):
            self.recover(rid)
        self.client.datasets[rid][1]["id"] = "distinct"
        self.assertFalse(list(self.folder.rglob("*.jsonl")))
        note = self.recover(rid)
        path = self.folder / note["file"]
        path.write_text("preserve me",encoding="utf8")
        with self.assertRaisesRegex(h.OrderError,"Existing recovery differs"):
            self.recover(rid)
        self.assertEqual(path.read_text(),"preserve me")
        self.assertEqual(self.client.orders,[rid])

    def test_cli_recovers_only_the_named_run_and_rejects_conflicting_commands(self):
        from contextlib import redirect_stderr, redirect_stdout
        from io import StringIO
        import os
        import sys
        from unittest.mock import patch

        rid = self.stopped_order()
        calls = list(self.client.calls)
        command = ["nse_history.py","collect",str(self.folder),"--partial","2026-01-02",rid]
        output = StringIO()
        with patch.dict(sys.modules, {"apify_client":Obj(ApifyClient=lambda *a,**kw:self.client)}), \
                patch.dict(os.environ, {"APIFY_TOKEN":"offline-example"}, clear=True), \
                patch.object(sys,"argv",command), redirect_stdout(output):
            h.main()
        result = json.loads(output.getvalue())
        self.assertEqual((result["run"],result["complete"],result["recovered_rows"]),(rid,False,2))
        self.assertNotIn("offline-example",output.getvalue())
        for extra in [["--attach","2026-01-02",rid],["--max-total-usd","1.00"]]:
            with patch.object(sys,"argv",command+extra), redirect_stderr(StringIO()), self.assertRaises(SystemExit) as ex:
                h.main()
            self.assertEqual(ex.exception.code,2)
        self.assertEqual(self.client.calls,calls)

    def test_partial_cannot_turn_a_complete_run_into_a_snapshot(self):
        self.quote()
        self.client.corrupt = "link"
        with self.assertRaises(h.OrderError):
            self.buy()
        self.client.corrupt = None
        rid = self.client.orders[0]
        with self.assertRaisesRegex(h.OrderError,"looks complete"):
            self.recover(rid)
        self.assertEqual(self.buy()["downloaded_rows"],6)
        with self.assertRaisesRegex(h.OrderError,"unfinished window"):
            self.recover(rid)
        self.assertEqual(len(self.client.orders),2)

    def test_new_filing_after_quote_can_be_inspected_but_never_completes_the_window(self):
        self.quote()
        self.client.corrupt = "link"
        with self.assertRaises(h.OrderError):
            self.buy()
        self.client.corrupt = None
        rid = self.client.orders[0]
        run = self.client.runs[rid]
        run["statusMessage"] = "Saved 3 announcements (2026-01-02 to 2026-01-31), capped by maxItems 3."
        for bad in ("short","duplicate"):
            self.client.corrupt = bad
            with self.assertRaises(h.OrderError):
                self.recover(rid)
        self.client.corrupt = None
        note = self.recover(rid)
        self.assertEqual((note["complete"],note["quoted_rows"],note["recovered_rows"]),(False,3,3))
        with self.assertRaises(h.OrderError):
            self.buy()
        self.assertFalse((self.folder / "2026-01-02.done").exists())
        self.assertEqual(self.client.orders,[rid])

    def test_mismatched_input_and_unexpected_filter(self):
        self.quote()
        last = self.client.stores[self.client.calls[-1]]["INPUT"]
        last["symbols"] = ["EXTRA"]
        with self.assertRaises(ValueError):
            self.buy()
        self.assertEqual(self.client.orders, [])


if __name__ == "__main__":
    unittest.main()
