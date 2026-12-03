# ITAI 3375 | Final project | Joseph Armijo

Version 1.0 • December 2, 2026 • Executed on the uploaded UCI source archive. Automated validation passed; human review remains pending.

## Start here
- `outputs/curated_encounters.csv` and `.sqlite`: usable 10,000-row dataset. SQLite table: `encounters`.
- `Final_Project.ipynb`: self-contained notebook; `pipeline.py`: matching Python implementation.
- `Data_Sheet.md`, `Governance_Plan.md`, `Short_Write_Up.md`: supporting documentation.
- `outputs/Validation_Record.md`, `validation.json`, `coverage.csv`, `excluded_rows.csv`, analysis tables: measured evidence.
- `data_dictionary.csv`: field definitions.

## Reproduce
Extract the package. Run `python pipeline.py` or open the notebook in Jupyter/Colab and run all cells. Python requires pandas and numpy (versions in requirements.txt). The pipeline uses local `diabetic_data.csv` or `source/diabetic_data.csv` if present, otherwise downloads UCI. If network access fails, extract the original archive from the UCI dataset page into the working folder. Raw source is intentionally not duplicated in this submission. SHA-256 in validation.json pins the exact input. The SQLite file and CSV can be used without rerunning the notebook. Rerunning regenerates review worksheets, so preserve completed human review separately.

## Human review and release
Open `outputs/manual_review_side_by_side.csv` in a spreadsheet. Each row shows source and output values for the same encounter. Inspect all 100 rows, checking each pair and the derived outcome (1 only for <30). A source ? in race legitimately becomes Unknown. Mark PASS or PROBLEM in human_status and describe any issue in human_issue; count all reviewed and problem rows, even accepted missingness. Update validation.json and the narrative documents with observed human counts. Do not claim AI or automated checks as human review. Keep the completed worksheet and resolve any unexplained discrepancy before release. No human review has been asserted in this package. Public release remains on hold pending human and privacy review.

## Attribution
Clore, Cios, DeShazo & Strack (2014), Diabetes 130-US Hospitals for Years 1999–2008, UCI, https://doi.org/10.24432/C5230J. CC BY 4.0 https://creativecommons.org/licenses/by/4.0/. Changes: sampling, field selection, normalization, filtering, generated keys and outcome. No endorsement implied. Source page: https://archive.ics.uci.edu/dataset/296/diabetes-130-us-hospitals-for-years-1999-2008

No model training, clinical deployment, external data linkage or synthetic generation. AI assisted in implementation and documentation; student review required.
