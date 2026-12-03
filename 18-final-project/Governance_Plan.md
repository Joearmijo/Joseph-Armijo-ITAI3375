# Governance and compliance plan | Module 12 structure
Joseph Armijo • ITAI 3375 • v1.0 | educational release candidate

## Project and affected people
Historical diabetes encounter data from UCI, used only for descriptive educational analysis. Affected people are patients represented in the source. Users are students and instructors. Data flow: official source → local acquisition and hash → sampled staging data → validation → identifier-minimized CSV and SQLite → reviewed classroom release. Raw source stays outside release. Do not link with external records or use for clinical decisions.

## Regulatory mapping
- CC BY 4.0: applies to redistribution and adaptation. Curator preserves attribution, license and modifications.
- HIPAA privacy/security/breach rules: relevant to identifiable health information held by covered entities or business associates. A student working with public research data is not automatically a covered entity or business associate. Formal source deidentification and institutional status are not established; no compliance certification. If identifiable information is discovered, stop and consult institutional privacy staff before further use.
- Human subjects research/Common Rule: educational secondary analysis of public data may fall outside regulated human-subjects research, but institutional determination is not established. Seek an institutional determination before research beyond the course.
- State privacy and breach law: applicability depends on identifiable data, jurisdiction and institutional status. Not determined; escalate any suspected exposure to institutional privacy staff. Do not assume exemptions.
- Fairness and nondiscrimination: educational subgroup analysis only; no eligibility or treatment decisions. Report missingness and underrepresentation; if use expands, obtain legal and institutional review.

## Roles and decision rights
Joseph Armijo, curator/owner: approves scope, source and transformation rules; owns access and corrections; can suspend release. Joseph Armijo, QA operator (same person in individual project): executes checks, logs failures and may block release; cannot mark manual reviews complete without performing them. Course instructor, proposed independent reviewer: may request remediation or reject submission; approval is not presumed. Institutional privacy/security office, escalation role: determines response to possible identification or disclosure and any legally required notices; no claim of assignment or prior approval. No independent QA signoff currently exists.

## Lifecycle gates
| Gate | Evidence | Decision |
|---|---|---|
| Acquisition | Source URL, license, hash, expected schema and row count | Owner blocks unverified source |
| Processing | Seed, transformation rules, excluded-row log | QA blocks undocumented changes |
| Validation | Unique IDs, valid categories/counts, CSV/SQLite reconciliation, group coverage, 100 human reviews | QA blocks unexplained errors |
| Release | Data sheet, license, privacy review, no original patient/encounter IDs | Owner approves classroom release only after gates |
| Maintenance | Version log, error reports, rerun after changes | Owner withdraws defective versions |

## Incident response
1. Within 1 hour of discovery: stop distribution, restrict access, preserve evidence and record time, affected version and issue. Do not share suspected sensitive rows.
2. Within 4 hours: curator identifies affected records and informs instructor; suspected privacy incidents go to institutional privacy/security staff through official channels.
3. Within 24 hours: assess scope, contain exposure, correct root cause and identify recipients. Institutional officials decide any legal notices and deadlines.
4. Before restoration: rerun checks, obtain appropriate review, document changes and issue corrected version or withdraw release. Inform recipients of replacement.
5. Within five business days: document cause, lessons and preventive changes. These are internal targets, not statutory deadlines.

## Unresolved gaps and release status
Source deidentification method, institutional legal classification, hospital-level coverage, consent and independent review are unverified. Source acquisition and automated gates passed: 10,000 records, zero invalid or duplicate encounters, zero full source mismatches and exact CSV/SQLite parity. Human review and independent approval remain pending. Release decision: HOLD for public portfolio distribution until human review and privacy review are complete. Classroom submission may be considered by the instructor with the gap explicitly disclosed. Source-row traceability permits linkage to the public source, so the export is not anonymous. No production use.

References: UCI https://doi.org/10.24432/C5230J ; CC BY https://creativecommons.org/licenses/by/4.0/ ; HHS https://www.hhs.gov/hipaa/for-professionals/privacy/laws-regulations/index.html ; https://www.hhs.gov/hipaa/for-professionals/special-topics/de-identification/index.html ; https://www.hhs.gov/hipaa/for-professionals/special-topics/research/index.html
