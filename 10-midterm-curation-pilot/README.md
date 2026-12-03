# Titanic Dataset Curation Plan and Working Pilot

## Overview

This project demonstrates a complete data curation lifecycle using the Titanic passenger survival dataset. It combines dataset selection, quality auditing, data transformation, governance, and responsible data practices into a reproducible Python workflow.

## Objective

Develop a documented and queryable classroom dataset without silently removing underrepresented groups, hiding missing values, or retaining unnecessary identifying information.

## Dataset Selection

Three candidate datasets were evaluated using licensing, provenance, quality, coverage, and maintenance.

| Dataset | Decision |
|---|---|
| Titanic | Selected |
| Adult Census Income | Rejected due to additional ethical and fairness concerns |
| Bank Marketing | Rejected because it presented fewer useful curation challenges |

## Tools and Technologies

- Python
- pandas
- Matplotlib
- Jupyter Notebook
- CSV and JSON
- Automated data profiling
- Manual quality validation

## Curation Workflow

1. Evaluate candidate datasets.
2. Preserve the original source and metadata.
3. Profile missing values and duplicate records.
4. Conduct manual quality and equity checks.
5. Remove unnecessary and outcome-leaking fields.
6. Generate derived analytical fields.
7. Produce curated outputs, documentation, and visualizations.

## Validation Results

| Metric | Result |
|---|---:|
| Original records | 1,309 |
| Original fields | 14 |
| Curated fields | 12 |
| Records removed | 0 |
| Exact duplicate rows | 0 |
| Manually reviewed records | 30 |
| Sample records with visible issues | 27 |
| Overall survival rate | 38.2% |

## Major Quality Findings

| Field | Missing Records | Missing Percentage |
|---|---:|---:|
| Body | 1,188 | 90.8% |
| Cabin | 1,014 | 77.5% |
| Lifeboat | 823 | 62.9% |
| Home and destination | 564 | 43.1% |
| Age | 263 | 20.1% |

Missingness differed considerably between passenger classes. Third-class passengers had the highest age missingness at 29.3%, compared with 12.1% for first class and 5.8% for second class.

## Curation Decisions

Six original fields were excluded: name, ticket, cabin, lifeboat, body number, and home/destination.

Missing values were preserved instead of imputed. No passenger records were removed.

Four fields were generated to improve traceability and analysis:

- Source record identifier
- Age band
- Family size
- Fare per person

## Governance and Responsible Use

The dataset is intended for historical classroom analysis and responsible AI education.

The project documents privacy risks, uneven demographic representation, historical consent limitations, and potential outcome leakage.

OpenML identifies the dataset license as Public, but additional permission verification is recommended before broader redistribution.

## Limitations

The dataset excludes crew members and does not document several demographic characteristics. It is unsuitable for modern operational decisions or broad conclusions about present-day populations.

No machine learning model was trained during this project.

## Reflection

The most surprising finding was how incomplete a widely used educational dataset could be. The quality audit revealed that missingness was particularly severe among third-class passengers.

The hardest decision was determining which fields should be removed without losing important analytical context. Removing incomplete rows would have hidden some of the very problems the project was intended to examine.

If I repeated this project, I would investigate missingness patterns in greater detail, expand the validation process, and compare alternative transformation strategies without automatically deleting incomplete records.

## Supporting Documentation

- [Midterm Project Report](ITAI3375_Midterm_JosephArmijo.pdf)
- [Midterm Presentation](ITAI3375_Midterm_Presentation_JosephArmijo.pptx)
- Python curation pipeline
- Jupyter notebook
- Data dictionary
- Quality audit results
- Equity assessment
- Visualizations

## Dataset Source

[OpenML Titanic Dataset 40945](https://www.openml.org/d/40945)
