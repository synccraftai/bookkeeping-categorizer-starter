"""YAML rule-based bank feed merchant cleaner & QuickBooks/Xero exporter."""

from __future__ import annotations

import csv
import re
from pathlib import Path
from typing import Any, Dict, List
import yaml

PREFIX_RX = re.compile(r"^(?:SQ\s*\*|PAYPAL\s*\*|AMZN\s+MKTP(?:\s+US)?\s*\*?|STRIPE\s*\*|TST\s*\*)+", re.I)


def clean_merchant(desc: str) -> str:
    s = PREFIX_RX.sub("", (desc or "").strip())
    s = re.sub(r"#\d+", " ", s)
    return re.sub(r"\s+", " ", s).strip().upper()


def load_rules(path: Path) -> List[Dict[str, str]]:
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return list(data.get("rules", []))


def categorize_feed(rows: List[Dict[str, str]], rules: List[Dict[str, str]]) -> List[Dict[str, Any]]:
    out = []
    for r in rows:
        norm = clean_merchant(r["description"])
        code, name = "9999", "Uncategorized"
        for rule in rules:
            if rule["pattern"].upper() in norm:
                code, name = rule["account_code"], rule["account_name"]
                break
        out.append({
            "date": r["date"],
            "description": r["description"],
            "merchant": norm,
            "amount": r["amount"],
            "account_code": code,
            "account_name": name,
        })
    return out


def export_quickbooks_and_xero(items: List[Dict[str, Any]], out_dir: Path) -> Dict[str, Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    qbo = out_dir / "quickbooks_import.csv"
    with qbo.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["Date", "Description", "Amount"])
        for x in items:
            w.writerow([x["date"], f"{x['merchant']} [{x['account_code']}]", x["amount"]])
    xero = out_dir / "xero_import.csv"
    with xero.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["*Date", "*Amount", "Payee", "Description", "AccountCode"])
        for x in items:
            w.writerow([x["date"], x["amount"], x["merchant"], x["description"], x["account_code"]])
    return {"qbo": qbo, "xero": xero}
