# ITAI 3375 – Course Reflection

**Joseph Armijo**  
Houston City College  
Fall 2026

## Introduction

Throughout ITAI 3375, I developed a stronger understanding of data curation and its importance throughout the artificial intelligence development lifecycle. Before this course, much of my attention was focused on programming, machine learning algorithms, and model performance. This course helped me recognize that reliable AI systems also depend on appropriate dataset selection, documentation, validation, governance, and responsible decision-making.

## Dataset Selection and Licensing

One of the first important lessons I learned was that publicly available data does not automatically mean it can be used for any purpose.

My Amazon Reviews 2023 licensing investigation demonstrated how a software repository can have a clear license while the associated dataset has unresolved usage permissions. This changed how I approach dataset selection because licensing problems can prevent an otherwise successful AI project from being released.

My repository comparison also demonstrated that the newest or largest dataset is not necessarily the best choice. Data accessibility, provenance, coverage, maintenance, and suitability for the intended task must all be considered.

## Data Quality and Validation

The quality audit and Titanic midterm project helped me understand the importance of investigating missing information and uneven representation.

In the Adult Census Income audit, one of the 20 manually reviewed records contained a definite missing-value problem. Other unusual values were investigated and accepted as plausible. This reinforced that unusual observations should not automatically be removed.

During the Titanic project, 27 of the 30 manually reviewed records contained at least one visible quality concern. Missingness was especially concentrated in certain fields and passenger classes.

These findings demonstrated that removing incomplete records without investigation can introduce additional bias or hide important limitations.

## Practical Data Processing

The extraction pipeline was an important technical learning experience. Although all eight source files were processed successfully, three of the 40 evaluated fields were not extracted correctly, resulting in 92.5% field-level accuracy.

The failures involved alternative compensation formatting, different skills labels, and remote work locations.

This project demonstrated that successful execution is not the same as successful data extraction. If I repeated the project, I would develop more flexible parsing rules, preserve additional source information, and expand the validation dataset.

## Knowledge Retrieval and Synthetic Data

The ROS 2 knowledge base demonstrated that retrieval performance depends on how documents are prepared and indexed.

The smaller fixed-size chunks achieved 100% top-three supporting evidence retrieval across 12 answerable questions, compared with 83.3% for the larger section-aware chunks. This result showed that preserving larger sections does not automatically improve retrieval performance.

The synthetic data project produced another important lesson. Adding 20 generated virginica records improved minority-class recall from 67.5% to 92.5% in one controlled experiment. However, the generated measurements did not fully capture the variation of the real observations.

These projects reinforced that evaluation must consider both measurable performance and the limitations of the experimental design.

## Governance and Business Decisions

The governance, labeling, cost model, and budget reduction projects helped me understand the organizational responsibilities associated with AI development.

A successful AI system requires clearly assigned ownership, documented approval requirements, quality assurance procedures, and an established incident response process.

I also learned that reducing a budget does not remove the responsibility to manage risks. Organizations must prioritize the checks that protect against the most consequential failures and document the remaining risks.

The hypothetical nature of these assignments also highlighted the difference between designing a process and demonstrating that it works in an operational environment.

## Final Project Reflection

My final project brought together dataset selection, data processing, validation, governance, documentation, and responsible data management.

I curated 10,000 historical hospital encounters and documented zero automated transformation mismatches. However, the project also identified 524 repeat patient encounters after a patient's first encounter in the sample, despite having zero duplicate encounter identifiers.

This was one of the most surprising findings of the semester because it demonstrated that record uniqueness does not establish statistical independence.

I also recognize that automated validation does not replace human review. The planned 100-record manual review was not completed in the recorded submission, and independent privacy and release approval remained unresolved.

If I repeated the project, I would complete the manual review earlier, obtain independent validation, investigate subgroup missingness, and evaluate patient-level sampling alternatives.

## What I Would Do Differently

If I completed this course again, I would make several improvements to my approach:

- Establish validation requirements before beginning data processing.
- Preserve source metadata and dataset versions consistently.
- Create reproducible environments with documented dependencies.
- Conduct larger and more representative manual samples.
- Obtain independent review whenever possible.
- Allocate more time to governance and documentation.
- Measure actual operational costs before making financial projections.
- Complete human validation before requesting public release approval.

## Professional Development

This course strengthened my technical abilities while also developing my understanding of professional accountability.

As I continue pursuing a career in artificial intelligence and robotics, I intend to apply these principles to machine learning, computer vision, autonomous vehicle systems, and other AI applications.

My most important takeaway is that trustworthy artificial intelligence begins with trustworthy data and transparent decision-making. A successful project is not simply one that produces an output. It is one that clearly documents how that output was produced, what its limitations are, and why it is appropriate for its intended purpose.
