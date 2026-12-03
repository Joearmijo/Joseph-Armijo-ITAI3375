# Public Dataset Assessment for Autonomous Vehicle Safety

## Overview

This project evaluates the National Highway Traffic Safety Administration's Fatality Analysis Reporting System (FARS) as a strategic data asset for the autonomous vehicle industry.

The assessment focuses on business value, data accessibility, maintenance requirements, FAIR principles, and dataset limitations.

## Dataset Information

| Category | Details |
|---|---|
| Dataset | Fatality Analysis Reporting System |
| Provider | National Highway Traffic Safety Administration |
| Industry | Autonomous vehicles and transportation safety |
| Historical Coverage Reviewed | 1975 to 2024 |
| Intended User | Director of Autonomous Vehicle Safety |
| Estimated Refresh Cycle | Annually |

## Objective

Determine whether publicly available fatal crash data can help autonomous vehicle safety teams identify and prioritize high-risk driving scenarios for simulation and vehicle testing.

## Business Value

- Reduces the need to independently collect decades of historical crash data.
- Supports research into pedestrian fatalities, roadway conditions, and crash locations.
- Helps prioritize safety testing scenarios.
- Provides standardized data through public downloads and an application programming interface.

## FAIR Evaluation

| Principle | Assessment |
|---|---|
| Findable | Strong |
| Accessible | Strong |
| Interoperable | Strong |
| Reusable | Strong with limitations |

The dataset supports common formats such as CSV, XLSX, XML, and JSON, making it suitable for multiple analytical environments.

## Quality Assessment

Five government documentation resources were reviewed to evaluate dataset accessibility, structure, and usability.

One documentation-level concern was identified: the publication delay between the crash year and the release of finalized annual data.

No individual crash records were audited, so a record-level error rate was not established.

## Limitations

- The dataset covers fatal crashes rather than all traffic accidents.
- Near misses and property damage events are not represented comprehensively.
- Annual publication delays reduce its usefulness for real-time decision-making.
- Historical crash patterns do not directly measure the performance of autonomous driving systems.

## Final Recommendation

Use FARS as a supplementary resource for autonomous vehicle safety planning and scenario prioritization, rather than as a standalone measure of autonomous vehicle performance.

## Reflection

This project helped me understand that the value of a dataset depends on the decision it supports, not simply its size or availability.

One important limitation was recognizing that fatal crash data represents only a portion of all driving safety events. A dataset can have strong documentation and accessibility while still lacking important coverage.

If I repeated this project, I would download a sample of the actual crash records, conduct a quantitative quality audit, and compare FARS with datasets covering nonfatal crashes and near misses.

## Supporting Documentation

[Full Business Asset Assessment](ITAI3375_L02_JosephArmijo.pdf)

## Data Sources

- [NHTSA FARS](https://www.nhtsa.gov/es/research-data/fatality-analysis-reporting-system-fars)
- [NHTSA File Downloads](https://www.nhtsa.gov/file-downloads)
- [NHTSA Crash API](https://crashviewer.nhtsa.dot.gov/CrashAPI)
- [FARS Analytical User's Manual](https://rosap.ntl.bts.gov/view/dot/89797)
