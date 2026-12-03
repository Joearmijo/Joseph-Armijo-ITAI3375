# ITAI 3375 Midterm Pilot: Titanic Curation Pipeline

Student: Joseph Armijo  
Course: ITAI 3375 Curating Data for AI  

## What this pilot does
This pilot ingests the Titanic passenger dataset, profiles missingness, runs basic equity/coverage checks, removes fields that are either direct identifiers or too outcome-leaking/sensitive for the pilot, and publishes a curated CSV plus documentation.

## How to run
1. Open a terminal in this folder.
2. Run: `python run_pipeline.py`
3. Check the `output/` and `charts/` folders.

The included `data/titanic_raw.csv` is a real data extract from OpenML dataset 40945. Source metadata is in `docs/source_info.json`.

## Files produced
- `output/titanic_curated.csv`: queryable curated dataset.
- `output/field_profile.csv`: missing counts and percentages.
- `output/equity_checks.csv`: who is in the data, thin/absent groups, uneven quality, and filtering impact.
- `output/removed_fields.csv`: what the pilot excluded and why.
- `output/data_dictionary.csv`: field definitions and rules.
- `output/manual_sample_review_30_rows.csv`: hand sample review.
- `charts/*.png`: visualizations for the report and presentation.

## Deliberately excluded from scope
This pilot does not train a prediction model, impute missing ages, or process a second dataset. It is a curation pilot, not a final production system.
