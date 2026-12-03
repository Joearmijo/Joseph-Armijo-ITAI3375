# Dataset Licensing and Permission Investigation

## Overview

This project investigates the licensing and usage permissions of the Amazon Reviews 2023 dataset published by McAuley Lab at the University of California San Diego.

The dataset contains approximately 571.54 million reviews and associated product metadata and is used in recommendation systems and natural language processing research.

## Objective

Determine whether the dataset has sufficient licensing documentation to support model training, commercial use, redistribution, and AI product development.

## Evidence Reviewed

| Source | Finding |
|---|---|
| McAuley Lab project website | Public downloads available without a clearly stated dataset license. |
| Hugging Face dataset card | Dataset documentation available, but no explicit reuse license identified. |
| Hugging Face licensing discussion | Maintainers indicated that the dataset was shared primarily for research purposes. |
| GitHub repository | MIT license identified for the associated code, but its applicability to raw data was not established. |
| Amazon Conditions of Use | Restrictions concerning commercial use, copying, and data extraction were identified. |

## Key Findings

- Five evidence sources were examined.
- Public availability does not automatically establish permission for commercial use.
- A software license does not necessarily apply to the dataset processed by that software.
- Dataset provenance and original content ownership must be considered before adoption.
- Permissions for commercial model training and distribution could not be confirmed.

## Final Recommendation

Do not approve the dataset for commercial product release until licensing uncertainty has been resolved.

Escalate the issue to a legal or data governance representative, obtain written permission, or select an alternative dataset with clearer licensing terms.

## Limitations

This investigation was based on publicly available documentation reviewed in September 2026. It did not include direct legal consultation or written authorization from the relevant rights holders.

The findings establish licensing uncertainty rather than a definitive legal determination.

## Reflection

This assignment helped me understand that publicly available data is not necessarily freely reusable data. One of the most important challenges was distinguishing between the license attached to the processing software and the permissions associated with the raw dataset.

I learned that unresolved licensing questions can affect an entire AI project's ability to reach production, regardless of model performance.

If I repeated this investigation, I would contact the dataset maintainers directly and develop a standardized licensing checklist to evaluate future datasets before beginning model development.

## Supporting Documentation

[Full Dataset Licensing Investigation](ITAI3375_A03_JosephArmijo.pdf)

## Sources

- [Amazon Reviews 2023 Project](https://amazon-reviews-2023.github.io/main.html)
- [Hugging Face Dataset](https://huggingface.co/datasets/McAuley-Lab/Amazon-Reviews-2023)
- [Dataset Licensing Discussion](https://huggingface.co/datasets/McAuley-Lab/Amazon-Reviews-2023/discussions/1)
- [Associated GitHub Repository](https://github.com/hyp1231/AmazonReviews2023)
