"""A billback inside the trade allowance is never added to trade (platform ruling 20261223-2316).

No database: the query text is checked here. The platform's
tests/test_consumer_claims_filter.py runs the same filter on Postgres.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import export_json  # noqa: E402


class Cursor:
    """Records each query as sent and answers with nothing."""

    def __init__(self):
        self.sent = []

    def execute(self, sql, params=None):
        assert sql.count("%s") == len(params or ())
        self.sent.append(sql)

    def fetchall(self):
        return []

    def fetchone(self):
        return {"n": 1, "gross": 2, "net": 1}


def test_filter_reads_the_platforms_flag():
    assert "(to_jsonb(a) ->> 'inside_trade_allowance') = 'true'" in export_json.NOT_INSIDE_TRADE


def test_deduction_mix_leaves_them_out_and_time_to_cash_does_not(monkeypatch):
    monkeypatch.setattr(export_json, "write_json", lambda *a, **k: None)  # it writes the shipped file
    cur = Cursor()
    export_json.export_retailers(cur)
    reads = [s for s in cur.sent if "FROM fct_retailer_deductions" in s]
    assert [export_json.NOT_INSIDE_TRADE in s for s in reads] == [False, True]


def test_every_deduction_total_and_stage_leaves_them_out():
    src = (ROOT / "scripts" / "export_json.py").read_text(encoding="utf-8")
    queries = [q for q in re.findall(r'execute\(f?"""(.*?)"""', src, re.S) if "SUM(d.deduction_amount)" in q]
    assert len(queries) == 3
    assert all("AND {NOT_INSIDE_TRADE}" in q for q in queries)
