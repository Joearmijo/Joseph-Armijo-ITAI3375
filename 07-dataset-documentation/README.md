# Palmer Penguins Dataset Documentation

## Overview

This project provides a comprehensive data sheet for the Palmer Penguins dataset, an ecological research dataset commonly used for data exploration, visualization, and machine learning education.

## Objective

Create complete dataset documentation that enables an unfamiliar user to understand the data, its origins, quality, limitations, and appropriate applications.

## Dataset Information

| Category | Details |
|---|---|
| Dataset | Palmer Penguins |
| Version | 0.1.1 |
| Records | 344 |
| Curated Fields | 8 |
| Raw Dataset Fields | 17 |
| Species | Adélie, Chinstrap, and Gentoo |
| Collection Period | 2007–2009 |
| License | CC0 |

## Documentation Coverage

- Dataset motivation and research funding
- Dataset composition and field definitions
- Original collection methods
- Processing and transformation decisions
- Recommended and inappropriate uses
- Distribution, licensing, and maintenance

## Quality Findings

The dataset documentation reports 333 complete records and 19 missing cells.

| Field | Missing Values |
|---|---:|
| Sex | 11 |
| Bill length | 2 |
| Bill depth | 2 |
| Flipper length | 2 |
| Body mass | 2 |

The statistical mechanism responsible for the missing values could not be established.

## Limitations

The dataset represents three penguin species from specific islands and breeding seasons. It should not be used to make generalizations about all penguin populations or current population sizes.

Five documentation gaps were identified, including missing-value causes, missingness mechanisms, record-level reconciliation, future maintenance schedules, and formal legal ownership.

## Reflection

This project helped me understand the importance of documenting a dataset before using it for machine learning. A dataset may appear simple while containing important limitations related to its collection methods, missing values, and intended applications.

One challenge was distinguishing information supported by the documentation from information that could not be verified.

If I repeated this project, I would independently profile the raw and curated datasets using Python and compare their fields and missing-value patterns. This would provide additional quantitative evidence alongside the existing documentation.

## Supporting Documentation

[Complete Palmer Penguins Data Sheet](ITAI3375_Lab04_JosephArmijo.pdf)

## Dataset Source

[Palmer Penguins Documentation](https://allisonhorst.github.io/palmerpenguins/)
