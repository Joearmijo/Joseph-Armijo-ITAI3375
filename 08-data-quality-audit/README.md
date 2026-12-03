# Adult Census Income Dataset Quality and Equity Audit

## Overview

This project evaluates the quality, completeness, representativeness, and suitability of the UCI Adult Census Income dataset for machine learning applications.

The audit combines automated profiling, manual record review, equity analysis, visualizations, and a prioritized remediation plan.

## Dataset Information

- Dataset: UCI Adult Census Income
- Records: 48,842
- Predictor features: 14
- Target: Binary income classification
- Original observation year: 1994
- License: CC BY 4.0

## Tools and Technologies

- Python
- pandas
- Matplotlib
- Jupyter Notebook
- CSV data processing
- Statistical profiling

## Seven Quality Dimensions

| Dimension | Audit Finding |
|---|---|
| Completeness | Significant missingness in three fields |
| Validity | Generally plausible values and categories |
| Consistency | Redundant education fields require validation |
| Uniqueness | Duplicate and conflicting records require attention |
| Accuracy | Individual record accuracy cannot be independently verified |
| Timeliness | Historical data from 1994 |
| Representativeness | Uneven demographic coverage |

## Automated Quality Findings

| Field | Missing Values |
|---|---:|
| Occupation | 2,809 |
| Workclass | 2,799 |
| Native country | 857 |

## Manual Validation

Twenty records were manually examined for missing information, category validity, numerical plausibility, and consistency.

One record contained a definite missing-value problem. Two records with unusually long work weeks were investigated and accepted as plausible.

The manual sample was deliberately selected and should not be treated as a representative estimate of the entire dataset's error rate.

## Equity Assessment

Four equity considerations were examined:

- Demographic group coverage
- Missingness across groups
- Target label distribution
- Intersectional representation and small group sizes

The audit identified uneven demographic representation and differences in income label distributions. Group-specific missingness remains an area requiring further analysis.

## Remediation Plan

High-priority recommendations include restricting the dataset to appropriate historical and educational applications, reporting subgroup metrics, preserving missingness, and avoiding unsupported conclusions about current populations.

Additional recommendations include duplicate detection, consistency checks, and minimum subgroup sample requirements.

## Final Recommendation

Accept with restrictions for educational analysis, historical benchmarking, and reproducible quality-audit practice.

Do not approve the dataset for present-day employment, credit, benefits, or other consequential individual decisions without current, purpose-specific data and additional fairness evaluation.

## Reflection

This project helped me understand that technically valid data can still contain serious limitations involving fairness, representation, and timeliness.

An important lesson was that unusual values should not automatically be treated as errors. Some extreme values were plausible and required investigation rather than deletion.

If I repeated this audit, I would increase the manual sample size, use stratified sampling, and calculate missing-value rates separately for demographic groups. I would also obtain a versioned dataset directly from the authoritative repository and record its checksum to improve reproducibility.

## Supporting Documentation

- [Complete Quality Audit Report](ITAI3375_Lab05_Joseph_Armijo.pdf)
- [Quality Audit Jupyter Notebook](ITAI3375_Lab05_Joseph_Armijo.ipynb)

## Dataset Source

[UCI Adult Census Income Dataset](https://doi.org/10.24432/C5XW20)
