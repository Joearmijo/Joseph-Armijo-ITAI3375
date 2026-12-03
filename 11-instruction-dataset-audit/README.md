# Instruction-Tuning Dataset Quality and Adoption Audit

## Overview

This project evaluates the Databricks Dolly 15K dataset for potential adoption in large language model instruction tuning.

The assessment examines licensing, response quality, task coverage, language representation, and production readiness.

## Dataset Information

| Category | Details |
|---|---|
| Dataset | Databricks Dolly 15K |
| Total examples | 15,011 |
| Task categories | 8 |
| Published language | English |
| License | CC BY-SA 3.0 |
| Intended application | Instruction tuning and data augmentation |

## Objective

Determine whether the dataset provides sufficient quality, documentation, coverage, and licensing clarity for direct production adoption.

## Evaluation Framework

The audit addressed five adoption questions:

1. Does the dataset fit the intended task?
2. Are training and derived works permitted?
3. What does manual response-quality review reveal?
4. Which topics, languages, and groups are represented?
5. Should the dataset be adopted or declined?

## Manual Audit Results

| Metric | Result |
|---|---:|
| Records reviewed | 20 |
| Records with flagged concerns | 5 |
| Records without identified concerns | 15 |
| Sample flag rate | 25% |
| Full-dataset error rate | Not established |

Identified concerns included misleading factual explanations, conceptual errors, spelling problems, and weak or unclear responses.

## Licensing Assessment

The published CC BY-SA 3.0 license permits reuse subject to its conditions, including attribution and applicable ShareAlike requirements.

The dataset publisher identifies commercial and academic model training as intended uses.

However, licensing obligations associated with particular model weights and outputs could not be conclusively determined and would require legal review.

## Coverage and Limitations

- The dataset primarily supports English instruction following.
- Contributor demographic information is insufficient for comprehensive equity evaluation.
- Specialized technical and high-risk domain coverage was not established.
- Some reference passages were truncated in the dataset viewer.
- The complete dataset was not downloaded or audited.
- The manual review was a convenience sample rather than a randomized sample.

## Final Recommendation

Decline direct adoption as a standalone production fine-tuning dataset.

Consider a limited, filtered research pilot only after additional quality evaluation, licensing review, and broader coverage testing.

## Reflection

This assignment helped me understand that an openly accessible instruction dataset can still contain response-quality problems and important representation gaps.

One challenge was distinguishing factual inaccuracies from minor wording problems and determining whether a response was suitable for training.

I also learned that a small manual sample can identify meaningful risks but cannot establish the quality of an entire dataset.

If I repeated this audit, I would download a versioned copy of the dataset, review at least 200 stratified records across all eight categories, use a second reviewer, and document disagreements before making an adoption decision.

## Supporting Documentation

[Complete Instruction Dataset Audit and Sample Review Log](ITAI3375_L07_JosephArmijo.pdf)

## Sources

- [Databricks Dolly 15K Dataset](https://huggingface.co/datasets/databricks/databricks-dolly-15k)
- [Databricks Dolly GitHub Repository](https://github.com/databrickslabs/dolly)
- [CC BY-SA 3.0 License](https://creativecommons.org/licenses/by-sa/3.0/legalcode)
