# AI Governance and Compliance Plan for Healthcare

## Overview

This project presents a governance and compliance framework for a hypothetical AI appointment reminder assistant operating in a New Mexico outpatient clinic.

The proposed system identifies appointments with an increased likelihood of being missed and helps staff determine when additional reminders or transportation information may be useful.

## Objective

Design an accountable AI governance framework that protects patient information, supports equitable outreach, maintains human oversight, and establishes clear responsibilities throughout the AI lifecycle.

## Project Scope

- Hypothetical outpatient healthcare organization
- Approximately 18,000 appointments over 24 months
- Advisory missed-appointment risk scores
- Restricted healthcare analytics environment
- Human-controlled patient outreach

The proposed system cannot independently cancel appointments, deny care, delay treatment, or make clinical decisions.

The appointment count is a planning assumption rather than an observed dataset size.

## Proposed Data Flow

Electronic health record scheduling data is transferred into a restricted analytics environment for model testing and evaluation. Approved scores are presented through a staff dashboard, and outreach decisions are documented.

Sensitive information is protected through access restrictions, data minimization, encryption, and audit logging.

## Regulatory and Governance Framework

| Framework | Area Addressed |
|---|---|
| HIPAA Privacy Rule | Patient information access and permitted use |
| HIPAA Security Rule | Electronic health information protection |
| HIPAA Breach Notification Rule | Incident assessment and reporting |
| ACA Section 1557 | Conditional nondiscrimination and accessibility considerations |
| New Mexico breach legislation | State-level reporting considerations and applicable exemptions |
| NIST AI Risk Management Framework | Voluntary AI risk management practices |

The regulatory mapping is based on the assumptions of the hypothetical clinic and requires current legal verification before implementation.

## Governance Roles

| Role | Responsibility |
|---|---|
| Project Sponsor | Funding and final deployment approval |
| Privacy Officer | Information access, privacy, and breach assessment |
| Security Officer | Security controls and incident containment |
| Clinical Safety Owner | Patient safety and equitable workflows |
| Data Steward | Data quality, provenance, and retention |
| Model Owner | Model evaluation, versioning, and monitoring |
| Compliance Counsel | Regulatory interpretation and reporting obligations |

Specific fictional role holders and their decision rights are documented in the complete governance plan.

## Proposed Deployment Requirements

| Requirement | Proposed Threshold |
|---|---|
| Missed-appointment recall | At least 70% |
| Reminder-offer-rate disparity | No more than 5 percentage points for sufficiently represented groups |
| Minimum group coverage | 100 eligible appointments |
| Known unauthorized information exposure | Zero |
| Staff training | All users trained |

Failed or unverified requirements prevent deployment until corrective actions and written approvals are completed.

These thresholds are proposed project requirements rather than measured results or legal requirements.

## Lifecycle Audit Checkpoints

- Project design and approval
- Every data extraction
- Every model version
- Predeployment evaluation
- Daily security monitoring
- Weekly model drift monitoring
- Monthly subgroup and data quality reviews
- Quarterly access reviews
- System changes and retirement

## Incident Response Plan

| Internal Target | Required Action |
|---|---|
| 15 minutes | Report incident and preserve evidence |
| 1 hour | Isolate affected systems and activate manual reminders |
| 4 hours | Assess severity and freeze affected models |
| 24 hours | Document breach assessment and evaluate patient harm |
| 48 hours | Confirm containment and test corrective measures |
| 72 hours | Resume operation only after written approval |

## Limitations

This project is a hypothetical governance design rather than an implemented healthcare system.

No actual patient records were reviewed, no model was trained, no incidents occurred, and no operational audits or incident response exercises were conducted.

The proposed dataset size, performance requirements, staffing roles, and response targets are planning assumptions.

Vendor agreements, actual data quality, legal applicability, accessibility, and security controls require independent verification.

## Final Recommendation

Hold deployment until data access approvals, applicable vendor agreements, security risk assessments, measured model performance, equity evaluations, incident response tests, and written launch approvals are completed.

Maintain manual appointment reminders whenever automated system requirements are not satisfied.

## Reflection

This project helped me understand that responsible AI development requires clear accountability throughout the entire system lifecycle.

One challenge was determining which individuals should have authority to approve, suspend, or restart an AI system. Assigning responsibility to a general team would not provide sufficient accountability during a serious incident.

I learned that strong governance requires measurable approval requirements, specific decision rights, and documented procedures for responding when something goes wrong.

If I repeated this project, I would conduct a simulated incident response exercise, create an approval checklist, test the proposed controls using fictional records, and obtain feedback from healthcare privacy and security professionals.

## Supporting Documentation

[Complete Governance and Compliance Plan](ITAI3375_L12_JosephArmijo.pdf)

## Reference Frameworks

- [HIPAA Security Rule](https://www.hhs.gov/hipaa/for-professionals/security/laws-regulations/index.html)
- [HIPAA Breach Notification Rule](https://www.hhs.gov/hipaa/for-professionals/breach-notification/index.html)
- [NIST AI Risk Management Framework](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf)
