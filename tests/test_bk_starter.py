import csv
from pathlib import Path
from bk_starter.categorizer import categorize_feed, export_quickbooks_and_xero, load_rules

ROOT = Path(__file__).resolve().parents[1]


def test_30_rules_and_qbo_xero_export(tmp_path: Path):
    rules = load_rules(ROOT / "rules" / "merchant_rules_30.yaml")
    assert len(rules) == 30
    with (ROOT / "sample_data" / "bank_feed_sample.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    items = categorize_feed(rows, rules)
    assert items[0]["account_code"] == "6100"
    assert items[2]["account_code"] == "6420"
    assert items[3]["account_code"] == "4000"
    assert items[4]["account_code"] == "9999"
    paths = export_quickbooks_and_xero(items, tmp_path)
    assert paths["qbo"].is_file() and paths["xero"].is_file()
