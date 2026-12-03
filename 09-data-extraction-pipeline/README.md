# Unstructured Data Extraction and Transformation Pipeline

## Overview

This project demonstrates a reproducible Python pipeline that transforms unstructured job-posting text into a structured and queryable CSV dataset.

The source files contain intentionally inconsistent formatting to simulate common challenges encountered during data extraction.

## Objective

Extract useful employment information while preserving source traceability, documenting transformation decisions, and measuring extraction accuracy.

## Tools and Technologies

- Python
- pandas
- Regular expressions
- Jupyter Notebook
- Pathlib
- CSV and JSON
- Automated data validation

## Source Data

| File Format | Count |
|---|---:|
| TXT | 4 |
| Markdown | 3 |
| LOG | 1 |
| Total | 8 |

The notebook generates simulated job-posting files that contain realistic formatting inconsistencies. These are demonstration records rather than verified job vacancies.

## Pipeline Workflow

1. Generate and inventory the source files.
2. Extract job titles, organizations, locations, compensation, and skills.
3. Preserve source filenames and paths.
4. Calculate completeness-based confidence scores.
5. Validate extracted fields against expected source values.
6. Export the curated dataset and validation records.

## Validation Results

| Metric | Result |
|---|---:|
| Source files processed | 8 of 8 |
| File processing failures | 0 |
| Records generated | 8 |
| Field-level validation checks | 40 |
| Correct field extractions | 37 |
| Failed field extractions | 3 |
| Extraction accuracy | 92.5% |
| Records with source traceability | 8 of 8 |

## Documented Extraction Failures

| Field | Cause |
|---|---|
| Compensation | The source used a salary value without a dollar sign. |
| Skills | The source used Skills instead of Requires. |
| Location | The source used a remote work location rather than a city and state. |

Three records received medium completeness-based confidence scores, while five received high scores.

## Design Decisions

Missing values were preserved rather than guessed. Each record retains its original source filename and path for verification.

The confidence score measures field completeness rather than independently verified correctness.

## Limitations

The extraction rules rely on specific text patterns and may fail when source formatting changes.

Hourly and annual compensation values are not normalized to a common unit. The pipeline also excludes information such as benefits, education requirements, experience requirements, and detailed job responsibilities.

The sample contains only eight controlled demonstration files, so the measured accuracy cannot be generalized to real-world job postings.

## Reproduction Instructions

Open the extraction pipeline notebook using Jupyter Notebook or another compatible Python environment.

Install pandas if necessary and run the notebook in a dedicated project directory.

The notebook creates the source files and generates the curated CSV, source inventory, validation results, and failure log.

Caution: The original notebook clears existing files from its source_files directory before generating demonstration inputs. Run it in an isolated project directory without important files in that folder.

## Reflection

This project helped me understand the difference between successfully processing a file and successfully extracting accurate information from it.

Although all eight source files were processed, three field values were missed because the extraction patterns were too restrictive. This demonstrated why validation is necessary even when a pipeline appears to run successfully.

If I repeated this project, I would expand the compensation and skills extraction patterns, add support for remote and hybrid locations, preserve raw source text, and normalize compensation into separate fields.

I would then rerun the original validation checks and test the improved pipeline against additional unseen source files.

## Supporting Documentation

- [Transformation Record](ITAI3375_Lab06_Joseph_Armijo_Transformation_Record.pdf)
- [Extraction Pipeline Notebook](ITAI3375_Lab06_Joseph_Armijo_Extraction_Pipeline.ipynb)
- [Curated CSV Dataset](curated_output.csv)
