"""CLI entrypoint for bookkeeping-categorizer-starter."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path
from typing import List

from .categorizer import categorize_feed, export_quickbooks_and_xero, load_rules


def main(argv: List[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Bank-feed categorizer for QuickBooks/Xero")
    p.add_argument("--feed", required=True)
    p.add_argument("--rules", default="rules/merchant_rules_30.yaml")
    p.add_argument("--out-dir", default="outputs")
    args = p.parse_args(argv)
    with open(args.feed, "r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    items = categorize_feed(rows, load_rules(Path(args.rules)))
    export_quickbooks_and_xero(items, Path(args.out_dir))
    print(f"Categorized {len(items)} transactions -> {args.out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
