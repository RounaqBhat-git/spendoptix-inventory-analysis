# SpendOptix Junior PM Take-Home — Inventory Data Quality & Discovery

This repository contains the analysis, cleaned datasets, live `ads.txt`/`app-ads.txt`/`sellers.json` verification evidence, a Python validation/deduplication script, and the 2-page final report for the SpendOptix.ai Junior Product Manager take-home assignment.

## Repository Structure

- `data/original_inventory.csv` — Exact 16-row inventory export from the assignment.
- `data/original_audience_split.csv` — Exact `tv9hindi.com` audience split table from the assignment.
- `data/cleaned_inventory.csv` — Standardized inventory with preserved `reach_m` and `floor_cpm_inr`, verified language fixes, eligibility status, and data quality flags.
- `data/cleaned_audience_split.csv` — Audited audience split with sum validation (`101%` error flagged) and orphaned-entity notes.
- `research/verification_evidence.md` — Public-source verification for 3 selected rows (`bhaskar.com`, `Way2News - Short News App`, `Netflix`) plus spot checks (`whatsapp.com`, `ndtv.in`, `sarkariresult.com`), with URLs and access dates.
- `scripts/clean_and_validate.py` — Standard-library-only Python script for label normalization, audience-split math validation, default-pricing checks, and same-publisher/duplicate detection.
- `SpendOptix_Junior_PM_TakeHome.pdf` — Final 2-page PM report.

## Setup & Running the Script

Requires **Python 3.10+** (tested on Python 3.14.6). No external dependencies are needed.

```bash
# Run built-in unit tests
python scripts/clean_and_validate.py --test

# Run validation, cleaning, and duplicate detection on the original CSVs
python scripts/clean_and_validate.py \
  --inventory data/original_inventory.csv \
  --audience data/original_audience_split.csv
```

Optional: pass `--out data/script_normalized_inventory.csv` to export the script's normalized inventory view.

## AI Usage Disclosure

AI tools were used to assist with data analysis, research, Python scripting and document preparation. The findings, assumptions and recommendations are based on the provided dataset and referenced public sources.
