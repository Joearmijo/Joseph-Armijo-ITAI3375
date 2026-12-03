# Hospital Readmission Data Curation for Artificial Intelligence

**Author:** Joseph Armijo  
**Course:** ITAI 3375 – Curating Data for AI  
**Institution:** Houston City College  
**Completed:** December 2026

## Overview

This project demonstrates a complete data curation lifecycle using the UCI Diabetes 130-US Hospitals for Years 1999–2008 dataset.

The project transforms a large historical healthcare dataset into a smaller, documented, validated, and reproducible resource for educational descriptive analysis.

The focus is on data quality, responsible data management, traceability, governance, and reproducibility rather than predictive model development.

## Objective

Create a structured dataset that allows students, instructors, and educational healthcare analysts to investigate historical hospital readmission patterns while understanding the limitations of the underlying data.

## Dataset Information

| Category | Details |
|---|---|
| Source | UCI Machine Learning Repository |
| Original records | 101,766 |
| Original fields | 50 |
| Curated records | 10,000 |
| Curated fields | 16 |
| Institutional coverage | 130 US hospitals and healthcare networks |
| Collection period | 1999–2008 |
| Sampling seed | 3375 |
| Source license | CC BY 4.0 |
| Unit of observation | Hospital encounter |

## Tools and Technologies

- Python
- pandas
- NumPy
- SQLite
- SQL
- Jupyter Notebook
- CSV and JSON
- SHA-256 source verification
- Automated data validation
- Statistical analysis
- Data governance and documentation

## Research Questions

1. What percentage of sampled hospital encounters resulted in readmission within 30 days?
2. How do readmission rates differ across age groups?
3. How does hospital stay duration relate to readmission?
4. How do previous inpatient and emergency visits relate to readmission?
5. Which demographic groups or variables have missing information or limited representation?

## Data Curation Lifecycle

### Acquisition

The original dataset was obtained from the UCI Machine Learning Repository. A SHA-256 checksum was recorded to support reproducibility and source verification.

### Sampling

A reproducible random sample of 10,000 encounters was selected without replacement using random seed 3375.

### Processing

Fifteen original fields were initially selected. Missing demographic values were normalized, numerical fields were validated, and original patient and encounter identifiers were removed from the curated output.

Three derived or traceability fields were added, producing a final dataset containing 16 fields.

### Data Minimization

Thirty-five unselected source fields and two original identifiers were excluded.

Unnecessary fields included weight, payer information, medical specialty, diagnosis codes, and individual medication fields.

The original dataset contained 98,569 missing weight values. Missing clinical measurements were not artificially imputed.

### Validation

The curated dataset was checked for invalid values, duplicate encounter identifiers, transformation errors, traceability, and consistency between CSV and SQLite outputs.

### Preservation and Access

The original submission includes structured CSV and SQLite outputs, a reproducible notebook, a Python pipeline, a data dictionary, validation evidence, and governance documentation.

Public redistribution of encounter-level data remains on hold pending human and privacy review.

## Automated Validation Results

| Validation Metric | Result |
|---|---:|
| Original records | 101,766 |
| Selected records | 10,000 |
| Records not selected through sampling | 91,766 |
| Selected records rejected | 0 |
| Invalid records | 0 |
| Duplicate encounter identifiers | 0 |
| Full source reconciliation checks | 10,000 |
| Transformation mismatches | 0 |
| Automated sample comparisons | 100 |
| Automated sample mismatches | 0 |
| Unknown race values | 232 |
| Unknown gender values | 0 |
| Repeat patient encounters after first | 524 |
| CSV and SQLite consistency | PASS |
| Derived outcome validation | PASS |
| Synthetic records generated | 0 |

## Human Validation Status

The original project planned a manual review of 100 encounters.

At the time of the recorded submission, automated comparisons had been completed for all 100 selected review records. However, zero completed human reviews were recorded.

The number of problems identified through human review remains unknown.

Automated validation does not replace human review or independent release approval.

## Analytical Findings

Of the 10,000 curated encounters, 1,094 had a recorded readmission within 30 days, representing 10.94% of the sample.

| Previous Inpatient Visits | Encounters | 30-Day Readmissions | Rate |
|---|---:|---:|---:|
| 0 | 6,722 | 557 | 8.29% |
| 3 | 359 | 81 | 22.56% |

These findings demonstrate historical associations and should not be interpreted as evidence of causation.

## Demographic Coverage

| Recorded Race Category | Encounters |
|---|---:|
| Caucasian | 7,443 |
| African American | 1,918 |
| Unknown | 232 |
| Asian | 58 |

This table shows selected categories rather than every category in the dataset.

Uneven demographic coverage and small subgroup sizes limit the reliability of broader conclusions.

## Governance and Responsible AI

The governance plan establishes requirements for source verification, data minimization, quality assurance, access control, release approval, maintenance, and incident response.

The project prohibits:

- Clinical decision-making
- Individual medical recommendations
- Patient reidentification
- External medical record linkage
- Production model deployment
- Unsupported causal conclusions

Original consent procedures, formal deidentification methods, institutional legal applicability, and independent release approval remain unresolved.

Removing original identifiers does not establish complete anonymization because source-row traceability remains available.

## Limitations

- The dataset contains historical observations from 1999 to 2008.
- One record represents an encounter rather than a unique patient.
- Some demographic groups have limited representation.
- Original clinical accuracy cannot be independently established.
- Manual review remains incomplete in the recorded submission.
- Independent privacy and release approval remain
