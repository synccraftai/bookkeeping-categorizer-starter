# Bookkeeping Categorizer Starter

![Python](https://img.shields.io/badge/python-3.10%2B-blue) ![License](https://img.shields.io/badge/license-MIT-green)

Clean noisy bank-feed merchant descriptors (`SQ *`, `PAYPAL *`, `STRIPE *`) and auto-map transactions using 30 customizable SaaS/e-commerce YAML rules with QuickBooks Online & Xero CSV exports.

## Quickstart
```bash
python -m bk_starter.cli --feed sample_data/bank_feed_sample.csv --rules rules/merchant_rules_30.yaml --out-dir outputs
pytest -v
```

## Explore More Self-Serve Tools
- Ready-to-deploy automation & finance template packs: https://synccraftai.xyz/store/

MIT License © 2026 SyncCraftAI (Alex Lin) · `hello@synccraftai.xyz`
