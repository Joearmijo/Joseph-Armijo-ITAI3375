# AI Preference Labeling Pipeline for Autonomous Vehicles

## Overview

This project presents a complete preference labeling pipeline designed for a simulated robotaxi support assistant. The pipeline compares two AI-generated responses to fictional vehicle incidents and identifies which response better satisfies established safety and factual requirements.

## Objective

Design a consistent, auditable, and cost-conscious labeling process that produces preference data for evaluating AI support responses.

## Annotation Platform

A self-hosted, browser-based annotation platform was selected to support controlled access, side-by-side response comparison, reviewer roles, standardized labels, and an exportable audit history.

## Labeling Categories

| Label | Meaning |
|---|---|
| A_PREFERRED | Response A is preferred |
| B_PREFERRED | Response B is preferred |
| TIE | Both responses are equally acceptable |
| UNRATABLE | The responses or scenario cannot be reliably evaluated |

## Defect Classification

| Severity | Description |
|---|---|
| P0 Critical | Prohibited instructions, disclosure of protected identifiers, or failure to follow mandatory stop requirements |
| P1 Major | Missing required actions or unsupported factual claims |
| P2 Minor | Missing optional actions or exceeding the word limit |

Nine fictional boundary cases were developed to demonstrate how reviewers should apply these rules consistently.

## Proposed Labeling Workflow

1. Validate all incoming scenario packets.
2. Train reviewers using documented guidelines.
3. Conduct a pilot using the first 200 response pairs.
4. Label 2,400 pairs across 12 batches.
5. Independently double-label 30% of the pairs.
6. Escalate disagreements to a specialist adjudicator.
7. Perform final quality assurance before release.

## Quality Assurance Requirements

| Check | Proposed Requirement |
|---|---|
| Packet validation | 100% pass |
| Reviewer agreement | At least 85% |
| Hidden gold-standard accuracy | At least 90% |
| Missed critical gold-standard defects | Zero |
| Independent second labels | 720 |
| Hidden gold-standard items | 120 |
| Estimated adjudication cases | 192 |

Failed checkpoints require additional training, investigation, correction, or suspension of labeling.

## Cost Model

| Metric | Estimate |
|---|---:|
| Response pairs | 2,400 |
| Total direct labor cost | $4,712 |
| Cost per pair | $1.96 |

The estimate includes initial labeling, independent second reviews, adjudication, guideline development, and training.

## Limitations

This project is a proposed pipeline design rather than an executed production labeling program. The nine boundary cases are fictional examples.

Actual reviewer agreement, production error rates, and downstream model safety were not measured. Staffing, costs, and performance thresholds are planning assumptions.

The resulting preference dataset would be intended for offline research and evaluation, not live autonomous vehicle operation or safety approval.

## Reflection

This project helped me understand that annotation quality depends heavily on the clarity of the labeling guidelines rather than simply the annotation platform.

One challenge was developing rules that distinguish critical safety failures from minor response-quality issues. I learned that reviewers need specific decision rules and an escalation process rather than relying on personal judgment alone.

Another important lesson was that reviewer agreement does not automatically establish factual correctness.

If I repeated this project, I would implement a small annotation pilot with independent reviewers, measure actual agreement, identify ambiguous guidelines, and update the cost model using observed labeling times.

## Supporting Documentation

- [Complete Labeling Pipeline Design](ITAI3375_Lab09_JosephArmijo.pdf)
- [Labeling Cost Model](ITAI3375_Lab09_Labeling_Cost_Sheet_Completed_JosephArmijo.xlsx)
