"""Client-mode tests for Contract to Cash (checklist §6).

Skipped unless the shared ``lailara_engagement`` lib is installed. Fixtures are
generated on the fly — no client identifiers, no committed data.
"""
from __future__ import annotations

from pathlib import Path

import pytest

pytest.importorskip("lailara_engagement")

import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import client_mode  # noqa: E402

LEDGER = (
    "invoice_id,retailer,invoice_date,invoice_amount,amount_received,payment_date\n"
    "INV1,Walmart,2023-01-05,1000,900,2023-01-30\n"    # 25 days
    "INV2,Walmart,2023-02-05,1000,850,2023-03-01\n"    # 24 days
    "INV3,Costco,2023-01-10,500,500,2023-02-01\n"      # 22 days
    "INV4,Costco,2023-02-10,500,450,2023-03-05\n"      # 23 days
)


def _write(d: Path, text=LEDGER, name="invoices.csv"):
    p = d / name
    p.write_text(text, encoding="utf-8")
    return p


def _cfg(d: Path, columns=None):
    import yaml
    p = d / "engagement.demo.yml"
    p.write_text(yaml.safe_dump({
        "client": {"name": "Cinderhaven Provisions (demo)"}, "engagement": {"id": "T-1"},
        "as_of_date": "2026-01-02", "demo": True, "columns": columns or {}}), encoding="utf-8")
    return p


def test_clean_ledger_computes_leakage(tmp_path):
    inp = _write(tmp_path)
    cfg = _cfg(tmp_path)
    res = client_mode.run(str(cfg), str(inp), str(tmp_path / "out"))
    assert res["status"] == "ok"
    assert res["total_invoiced"] == 3000.00
    assert res["total_net"] == 2700.00
    assert res["total_leakage"] == 300.00
    assert res["leakage_pct"] == 10.0
    assert res["cents_per_dollar"] == 90.0
    assert Path(res["report"]).is_file() and Path(res["csv"]).is_file()


def test_per_retailer_leakage_and_time_to_cash(tmp_path):
    inp = _write(tmp_path)
    cfg = _cfg(tmp_path)
    res = client_mode.run(str(cfg), str(inp), str(tmp_path / "out"))
    import csv as _csv
    rows = {r["retailer"]: r for r in _csv.DictReader(open(res["csv"], encoding="utf-8"))}
    assert float(rows["Walmart"]["leakage_pct"]) == 12.5
    assert float(rows["Walmart"]["avg_days_to_cash"]) == 24.5     # (25+24)/2
    assert float(rows["Costco"]["leakage_pct"]) == 5.0
    assert float(rows["Costco"]["avg_days_to_cash"]) == 22.5      # (22+23)/2


def test_deliverable_prints_basis_window_draft(tmp_path):
    inp = _write(tmp_path)
    cfg = _cfg(tmp_path)
    res = client_mode.run(str(cfg), str(inp), str(tmp_path / "out"))
    html = Path(res["report"]).read_text(encoding="utf-8")
    assert "gross invoiced dollars vs net cash received" in html
    assert "Window: invoices" in html
    assert "90.0¢ of every invoiced dollar" in html
    assert "DRAFT" in html
    assert "Basis" in html   # provenance footer extra


def test_window_label_tracks_invoice_span_not_a_hardcode(tmp_path):
    """The rendered Window label must be the ACTUAL invoice-date span and must
    move with the data. A numbers-only suite (as this one was) would pass a
    hardcoded span that happened to match the demo — the failure mode that let
    the trade-spend adapter quote 26 weeks of data as 'trailing 52 weeks'.

    Both halves: assert the label tracks each distinct span, AND assert the
    other span (a stand-in for a plausible hardcoded window) is absent."""
    res_a = client_mode.run(str(_cfg(tmp_path)), str(_write(tmp_path)), str(tmp_path / "out_a"))
    html_a = Path(res_a["report"]).read_text(encoding="utf-8")
    assert "Window: invoices Jan 05, 2023 to Feb 10, 2023" in html_a
    assert "Aug 20, 2024" not in html_a

    ledger_b = ("invoice_id,retailer,invoice_date,invoice_amount,amount_received,payment_date\n"
                "INV9,Walmart,2024-08-20,1000,900,2024-09-15\n")
    res_b = client_mode.run(str(_cfg(tmp_path)),
                            str(_write(tmp_path, text=ledger_b, name="inv_b.csv")),
                            str(tmp_path / "out_b"))
    html_b = Path(res_b["report"]).read_text(encoding="utf-8")
    assert "Window: invoices Aug 20, 2024 to Aug 20, 2024" in html_b
    assert "Jan 05, 2023" not in html_b          # not fixed to span A

    for html in (html_a, html_b):
        low = html.lower()
        assert "trailing 52" not in low and "52-week" not in low and "52 week" not in low
        assert "365d" not in low and "trailing 365" not in low


def test_missing_amount_received_blocks(tmp_path):
    text = LEDGER.replace(",amount_received", ",x_received").replace(
        ",900,", ",").replace(",850,", ",").replace(",500,", ",").replace(",450,", ",")
    # simpler: drop the column entirely
    import pandas as pd
    inp = tmp_path / "invoices.csv"
    df = pd.read_csv(_write(tmp_path, name="tmp.csv")).drop(columns=["amount_received"])
    df.to_csv(inp, index=False)
    cfg = _cfg(tmp_path)
    res = client_mode.run(str(cfg), str(inp), str(tmp_path / "out"))
    assert res["status"] == "blocked"
    report = Path(res["readiness_report"]).read_text(encoding="utf-8")
    assert "amount_received" in report


def test_unpaid_invoice_excluded_from_time_to_cash(tmp_path):
    text = LEDGER + "INV5,Walmart,2023-03-05,1000,0,\n"   # unpaid: blank payment_date
    inp = _write(tmp_path, text=text)
    cfg = _cfg(tmp_path)
    res = client_mode.run(str(cfg), str(inp), str(tmp_path / "out"))
    assert res["status"] == "ok"
    import csv as _csv
    rows = {r["retailer"]: r for r in _csv.DictReader(open(res["csv"], encoding="utf-8"))}
    # Walmart time-to-cash unchanged (24.5) — the unpaid invoice is excluded.
    assert float(rows["Walmart"]["avg_days_to_cash"]) == 24.5


def test_open_receivable_excluded_from_leakage(tmp_path):
    """An unpaid invoice (blank payment_date, nothing received) is an open
    receivable, not leakage: totals match the four paid invoices alone, and the
    report discloses the exclusion."""
    text = LEDGER + "INV5,Walmart,2023-03-05,1000,0,\n"
    res = client_mode.run(str(_cfg(tmp_path)), str(_write(tmp_path, text=text)), str(tmp_path / "out"))
    assert res["status"] == "ok"
    assert res["total_invoiced"] == 3000.00
    assert res["total_leakage"] == 300.00
    assert res["cents_per_dollar"] == 90.0
    assert res["n_invoices"] == 4
    assert res["n_open"] == 1 and res["open_amount"] == 1000.00
    import csv as _csv
    rows = {r["retailer"]: r for r in _csv.DictReader(open(res["csv"], encoding="utf-8"))}
    assert float(rows["Walmart"]["leakage_pct"]) == 12.5
    html = Path(res["report"]).read_text(encoding="utf-8")
    assert "1 open invoice(s) totalling $1,000" in html


def test_partial_payment_without_date_still_counts(tmp_path):
    """Only zero-received, undated invoices are open. Cash received without a
    date is a payment, so its shortfall stays in leakage."""
    text = LEDGER + "INV5,Walmart,2023-03-05,1000,600,\n"
    res = client_mode.run(str(_cfg(tmp_path)), str(_write(tmp_path, text=text)), str(tmp_path / "out"))
    assert res["total_invoiced"] == 4000.00
    assert res["total_leakage"] == 700.00
    assert res["n_open"] == 0


def test_no_payment_date_column_keeps_zero_received_in_leakage(tmp_path):
    """Without payment_date an unpaid invoice cannot be identified, so it stays
    in the basis and the report says so."""
    text = ("invoice_id,retailer,invoice_date,invoice_amount,amount_received\n"
            "INV1,Walmart,2023-01-05,1000,900\n"
            "INV2,Walmart,2023-02-05,1000,0\n")
    res = client_mode.run(str(_cfg(tmp_path)), str(_write(tmp_path, text=text)), str(tmp_path / "out"))
    assert res["total_leakage"] == 1100.00
    assert res["n_open"] == 0
    html = Path(res["report"]).read_text(encoding="utf-8")
    assert "cannot be told apart from leakage" in html


def test_header_mapping(tmp_path):
    text = (
        "Invoice #,Customer,Invoice Date,Billed,Paid,Paid Date\n"
        "INV1,Walmart,2023-01-05,1000,900,2023-01-30\n"
        "INV2,Costco,2023-01-10,500,500,2023-02-01\n"
    )
    inp = _write(tmp_path, text=text)
    cfg = _cfg(tmp_path, columns={"invoice_id": "Invoice #", "retailer": "Customer",
                                  "invoice_date": "Invoice Date", "invoice_amount": "Billed",
                                  "amount_received": "Paid", "payment_date": "Paid Date"})
    res = client_mode.run(str(cfg), str(inp), str(tmp_path / "out"))
    assert res["status"] == "ok"
    assert res["total_invoiced"] == 1500.00
    assert res["total_leakage"] == 100.00
