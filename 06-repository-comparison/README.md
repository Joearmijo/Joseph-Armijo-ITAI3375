# Dataset Repository Evaluation and Selection

## Overview

This project compares three data repositories to determine which provides the most appropriate dataset for developing a hospital readmission classification research prototype.

The proposed machine learning task was to predict whether an adult inpatient with diabetes would be readmitted within 30 days of hospital discharge.

## Repositories Evaluated

| Repository | Candidate Dataset |
|---|---|
| UCI Machine Learning Repository | Diabetes 130-US Hospitals for Years 1999–2008 |
| Kaggle | Republished Diabetes 130-US Hospitals dataset |
| PhysioNet | MIMIC-IV Version 3.1 |

## Evaluation Framework

Each repository was assessed using five criteria:

1. License and usage permissions
2. Data provenance
3. Data quality
4. Dataset coverage
5. Maintenance and versioning

## Comparative Results

| Criterion | UCI | Kaggle | PhysioNet |
|---|---|---|---|
| License | Clear CC BY 4.0 | Licensing conflict | Clear but restricted |
| Provenance | Strong | Secondary source | Very strong |
| Quality | Missing data concerns | Same source limitations | Strong documentation |
| Coverage | Multiple hospitals, historical data | Same as UCI | Newer, single medical center |
| Maintenance | Stable historical dataset | Active platform, historical data | Versioned releases |

## Quality Findings

The UCI dataset contains 101,766 encounters collected from 130 hospitals and integrated delivery networks.

Four documented fields with missing values were investigated:

| Field | Approximate Missingness |
|---|---:|
| Weight | 97% |
| Payer code | 40% |
| Medical specialty | 47% |
| Race | 2% |

All four fields had missing values, and three had missingness of approximately 40% or greater.

Three Kaggle documentation sources were also examined, revealing one licensing inconsistency between the republished dataset and its authoritative UCI source.

PhysioNet documentation and release notes were reviewed, but restricted patient records were not accessed.

## Final Recommendation

Select the UCI Diabetes 130-US Hospitals dataset for the initial research prototype because it provides:

- A clearly documented CC BY 4.0 license
- Traceable data provenance
- An existing readmission outcome
- Broad institutional coverage
- Fewer access barriers

Kaggle was not recommended because of conflicting license information. PhysioNet was identified as a potential future research resource but would require credentialing, a data use agreement, and additional data engineering.

## Limitations

- The UCI dataset contains historical clinical data from 1999 to 2008.
- Missing values and demographic coverage may introduce bias.
- Historical clinical patterns may not represent current medical practices.
- This project evaluated repository documentation rather than performing a new record-level audit.
- No predictive model was trained during this repository comparison.

## Reflection

This project helped me understand that selecting a dataset involves much more than finding data that matches a machine learning task.

The main challenge was balancing accessibility, licensing, data quality, coverage, and maintenance. Although PhysioNet offered newer clinical data and stronger maintenance practices, its access restrictions and additional engineering requirements made UCI more practical for an initial prototype.

I learned that the newest or largest dataset is not always the best option for a specific project.

If I repeated this evaluation, I would conduct a reproducible record-level quality audit of the selected dataset and investigate demographic coverage before proceeding with model development.

## Connection to Final Project

The UCI Diabetes 130-US Hospitals dataset selected during this evaluation was later used in my final hospital readmission data curation project.

This demonstrates how repository evaluation and responsible dataset selection support subsequent data processing, validation, documentation, and governance decisions.

## Supporting Documentation

[Full Repository Comparison Report](ITAI3375_L03_JosephArmijo.pdf)

## Data Sources

- [UCI Diabetes 130-US Hospitals Dataset](https://doi.org/10.24432/C5230J)
- [Kaggle Diabetes Readmission Prediction](https://www.kaggle.com/c/1056lab-diabetes-readmission-prediction)
- [PhysioNet MIMIC-IV Version 3.1](https://doi.org/10.13026/kpb9-mt58)
