# AI Data Curation Portfolio

**Joseph Armijo**

ITAI 3375 | Curating Data for AI  
Houston City College | Fall 2026

## About Me

I am a student pursuing a bachelor's degree in artificial intelligence and robotics, with an associate degree in artificial intelligence and machine learning.

My professional interests include machine learning, data science, computer vision, autonomous vehicles, robotics, and responsible AI development. I am particularly interested in developing reliable AI systems through high-quality data, reproducible workflows, and responsible engineering practices.

## About This Portfolio

This portfolio demonstrates my understanding and practical application of data curation throughout the AI development lifecycle.

It contains 18 documented project folders representing 20 coursework components completed throughout the Fall 2026 semester. Each project includes its purpose, methodology, findings, decisions, limitations, supporting documentation, and lessons learned.

The portfolio emphasizes measurable results, responsible data management, transparency, and reproducibility rather than simply demonstrating familiarity with software tools.

## Featured Projects

| Project | Key Accomplishment |
|---|---|
| [Hospital Readmission Data Curation](18-final-project/) | Curated 10,000 hospital encounters with zero automated transformation mismatches. |
| [Titanic Curation Pilot](10-midterm-curation-pilot/) | Curated 1,309 records while documenting missingness, equity concerns, and field removal decisions. |
| [ROS 2 Knowledge Base](12-knowledge-base-retrieval/) | Achieved 100% top-three supporting evidence retrieval across 12 answerable evaluation questions using fixed-size chunks. |
| [Data Extraction Pipeline](09-data-extraction-pipeline/) | Processed eight source files and achieved 92.5% field-level extraction accuracy. |
| [Synthetic Data Evaluation](14-synthetic-data-evaluation/) | Improved minority-class recall from 67.5% to 92.5% in one controlled experiment. |

## Technical Skills

### Programming and Data Processing

- Python
- SQL and SQLite
- pandas
- NumPy
- scikit-learn
- Matplotlib
- Jupyter Notebook
- Regular expressions
- CSV and JSON processing

### Data Curation and Quality

- Dataset discovery and evaluation
- Data cleaning and transformation
- Data validation and profiling
- Data quality auditing
- Data provenance and traceability
- FAIR data principles
- Dataset licensing
- Metadata and data dictionaries
- Reproducible data pipelines

### Artificial Intelligence and Machine Learning

- Instruction dataset evaluation
- Preference labeling
- Knowledge base development
- Information retrieval
- TF-IDF and cosine similarity
- Synthetic data generation
- Classification evaluation
- Bias and equity assessment

### Governance and Business Strategy

- AI governance and compliance
- Privacy and responsible data practices
- Risk assessment
- Quality assurance
- Incident response planning
- Cost modeling
- Business case development
- Technical and professional communication

## Portfolio Projects

### Data Discovery and Evaluation

These projects demonstrate dataset discovery, industry research, licensing evaluation, and responsible dataset selection.

| Project | Description |
|---|---|
| [01. Industry Data Curation](01-industry-data-curation/) | Examines data curation in autonomous vehicle perception and mapping using Zoox as an industry example. |
| [02. AI Job Market Analysis](02-ai-job-market-analysis/) | Evaluates five data-related job postings and identifies professional skill requirements and development opportunities. |
| [03. FAIR and Open Data](03-fair-and-open-data/) | Explains how confidential employee data can follow FAIR principles without becoming publicly accessible. |
| [04. Dataset Business Asset](04-dataset-business-asset/) | Evaluates the NHTSA Fatality Analysis Reporting System for autonomous vehicle safety planning. |
| [05. Dataset Licensing](05-dataset-licensing/) | Investigates licensing uncertainty and commercial reuse permissions for Amazon Reviews 2023. |
| [06. Repository Comparison](06-repository-comparison/) | Compares UCI, Kaggle, and PhysioNet for a hospital readmission research task. |

### Data Quality and Processing

These projects demonstrate practical data documentation, quality assessment, transformation, and reproducible curation.

| Project | Description |
|---|---|
| [07. Dataset Documentation](07-dataset-documentation/) | Creates a comprehensive data sheet for the Palmer Penguins dataset. |
| [08. Data Quality Audit](08-data-quality-audit/) | Evaluates seven quality dimensions and four equity considerations using the UCI Adult Census Income dataset. |
| [09. Data Extraction Pipeline](09-data-extraction-pipeline/) | Transforms unstructured job-posting files into a structured and validated CSV dataset. |
| [10. Midterm Curation Pilot](10-midterm-curation-pilot/) | Implements a complete Titanic dataset curation workflow with quality checks, documentation, and visualizations. |

### AI Data Development

These projects focus on preparing, evaluating, and improving data used in artificial intelligence systems.

| Project | Description |
|---|---|
| [11. Instruction Dataset Audit](11-instruction-dataset-audit/) | Evaluates Databricks Dolly 15K for potential production instruction-tuning adoption. |
| [12. Knowledge Base Retrieval](12-knowledge-base-retrieval/) | Builds and evaluates a local ROS 2 technical knowledge retrieval system using two chunking strategies. |
| [13. Preference Labeling Pipeline](13-preference-labeling-pipeline/) | Designs annotation guidelines, quality checkpoints, and a cost model for a simulated robotaxi support assistant. |
| [14. Synthetic Data Evaluation](14-synthetic-data-evaluation/) | Generates synthetic Iris observations and evaluates their quality, coverage, bias, and classification performance. |

### Governance and Business Strategy

These projects demonstrate accountability, regulatory awareness, financial planning, and risk-based decision-making.

| Project | Description |
|---|---|
| [15. Governance and Compliance](15-governance-and-compliance/) | Develops a governance framework for a hypothetical healthcare appointment reminder assistant. |
| [16. Curation Business Case](16-curation-business-case/) | Develops a three-year financial model and business case for a customer service data curation program. |
| [17. Budget Reduction Memo](17-budget-reduction-memo/) | Proposes a risk-based quality assurance strategy under a 50% budget reduction. |

### Final Project

| Project | Description |
|---|---|
| [18. Hospital Readmission Data Curation](18-final-project/) | Demonstrates the complete data curation lifecycle using historical healthcare data, including sampling, transformation, validation, SQL analysis, governance, and documentation. |

## Final Project Highlights

The final project uses the UCI Diabetes 130-US Hospitals for Years 1999–2008 dataset to create a reproducible educational resource for descriptive healthcare analysis.

| Metric | Result |
|---|---:|
| Original hospital encounters | 101,766 |
| Curated hospital encounters | 10,000 |
| Final dataset fields | 16 |
| Automated transformation mismatches | 0 |
| Duplicate encounter identifiers | 0 |
| Automated sample comparisons | 100 |
| Automated sample mismatches | 0 |
| Recorded 30-day readmission rate | 10.94% |

The project also identified 524 repeat patient encounters after a patient's first encounter in the sample, demonstrating that unique records do not necessarily represent unique individuals.

Automated validation was completed successfully. Recorded human validation and independent privacy and release approval remain outstanding.

The project was designed for educational descriptive analysis, not clinical decision-making or production deployment.

[View the Complete Final Project](18-final-project/)

## Responsible AI and Data Management

Throughout this portfolio, I emphasize the importance of:

- Verifying data provenance and licensing before use.
- Documenting missing information and unsuccessful validation checks.
- Avoiding unsupported assumptions and conclusions.
- Identifying underrepresented groups and potential bias.
- Protecting personal and sensitive information.
- Maintaining human accountability.
- Establishing measurable quality requirements.
- Supporting reproducibility through code and documentation.

Restricted record-level data is not publicly redistributed when appropriate release permissions or governance approvals remain unresolved.

## Course Reflection

Throughout this course, I developed a stronger understanding of how data quality, documentation, governance, and accountability influence the reliability of AI systems.

One of the most important lessons was that a technically successful pipeline does not guarantee that the resulting data is accurate, representative, or appropriate for every application.

Several projects revealed unexpected limitations involving missing information, incomplete representation, licensing uncertainty, extraction failures, and synthetic data coverage. These findings reinforced the importance of reporting problems rather than hiding them.

My goal is to apply these practices to future projects in artificial intelligence, machine learning, autonomous vehicles, and robotics.

[Read My Complete Course Reflection](REFLECTION.md)

## Contact

**GitHub:** [Joearmijo](https://github.com/Joearmijo)

## Acknowledgments

This portfolio was developed as part of ITAI 3375 at Houston City College during the Fall 2026 semester.

Original datasets, software, documentation, and third-party resources are attributed within their respective project folders.

The projects are intended for educational and professional portfolio purposes. Reported experimental results are limited to their documented evaluation conditions, while hypothetical designs and financial projections are identified as estimates rather than observed outcomes.
