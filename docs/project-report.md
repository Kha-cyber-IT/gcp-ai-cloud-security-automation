# Project technical report

## Purpose

I built this project in a temporary KodeKloud GCP Playground to practise cloud security, DevSecOps, security automation and GRC. The aim was to deploy infrastructure, identify weaknesses, remediate them, verify the improvements and automate future assessments.

## Architecture

```mermaid
flowchart TD
    T[Terraform] --> G[GCP VPC, subnet, firewall and Shielded VM]
    CLI[Google Cloud CLI] --> B[Secure Cloud Storage bucket]
    T --> C[Checkov IaC assessment]
    G --> L[Python live security scanner]
    B --> L
    G --> P[Prowler assessment - limited coverage]
    C --> F[Failed IaC findings]
    F --> AI[Gemini AI recommendations]
    F --> M[Compliance mapper]
    L --> M
    AI --> H[Human review]
    AI --> R[Security reports]
    M --> R
    L --> R
    R --> B
    GH[GitHub push or pull request] --> CI[GitHub Actions Checkov scan]
    CI --> Gate[CI security check]
    CI --> Artifact[GitHub report artifact]
```

The live pipeline and GitHub CI pipeline are separate. GitHub Actions does not currently run Gemini, access the GCP project or upload reports to the bucket.

## Tools and infrastructure

| Component | Implementation |
|---|---|
| Infrastructure as Code | Terraform with Google provider |
| Cloud administration | Google Cloud CLI and Cloud Shell |
| Network | Custom VPC, regional private subnet, internal HTTPS firewall |
| VM | Debian Shielded VM, e2-micro, no public IP, Secure Boot, vTPM, integrity monitoring |
| Storage | Public access prevention, uniform bucket-level access, object versioning |
| IaC assessment | Checkov |
| Live assessment | Prowler and targeted Python scanner |
| Compliance | Python mapping to ISO 27001:2022 and NIST CSF 2.0 |
| AI | Gemini 3.1 Flash-Lite |
| Orchestration | Bash |
| Continuous scanning | GitHub Actions |

## Results

| Assessment | Pass | Fail | Unknown / skipped |
|---|---:|---:|---:|
| Initial Checkov | 26 | 5 | 0 skipped |
| Checkov after remediation | 29 | 2 | 0 skipped |
| GitHub Actions Checkov | 29 | 2 | 0 skipped |
| Targeted live scanner | 13 | 0 | 0 unknown |

The Checkov pass rate improved from 83.87% to 93.55%, an increase of 9.68 percentage points. Failed checks decreased by 60%. The live scanner verified only 13 selected controls; this is not evidence of complete cloud security.

## Findings and remediation

| Check ID | Finding | Outcome |
|---|---|---|
| CKV_GCP_26 | VPC Flow Logs | Enabled and verified at 20% sampling |
| CKV_GCP_74 | Private Google Access | Enabled and verified |
| CKV_GCP_32 | Project-wide SSH keys | Blocked and verified |
| CKV_GCP_38 | Customer-supplied encryption keys for critical VM disks | Open; assess classification and key management requirements |
| CKV_GCP_62 | Storage access logging | Open; assess appropriate logging configuration and permissions |

The bucket uses Google-managed encryption by default; the encryption finding concerns key management rather than a claim that disks are unencrypted. CSEK and CMEK are distinct approaches. Remaining findings were not suppressed.

## Live assessment coverage

Prowler ran 118 checks but produced limited assessment records. At least one MANUAL record concerned Access Approval, which could not be evaluated because service usage permissions were restricted. Zero reported failures did not establish zero risks.

I built a read-only Python scanner using authenticated gcloud commands to check VM, subnet, firewall and bucket controls. It classifies results as PASS, FAIL or UNKNOWN and writes a JSON report. The scanner covers named lab resources rather than discovering every resource in a project.

## Compliance and AI

The compliance mapper associates technical checks with relevant framework controls. Examples include ISO 27001 Annex A 8.15 (logging), 8.20 (network security) and 8.3 (information access restriction), and NIST CSF 2.0 DE.CM-01 (network monitoring) and PR.PS-04 (log records). These are indicative associations, not a certification or complete control assessment.

Gemini receives sanitised failed-check IDs and descriptions from Checkov JSON, not raw account details or credentials. It explains risk and suggests remediation. Earlier outputs included incorrect cloud-provider and framework references, so human review is necessary. No AI-generated change is applied automatically.

## Automation

Run the following only in an authorised GCP environment after adapting lab identifiers, dependencies and authentication:

```bash
bash scripts/run_security_pipeline.sh
```

The pipeline performs Checkov scanning, failed-check extraction, live scanning, compliance mapping, AI analysis and upload of five timestamped reports. If AI fails, the core assessment continues with a manual-review notice. The original playground and virtual environment paths are lab-specific.

GitHub Actions triggers on pushes to main, pull requests targeting main and manual dispatch. It runs Checkov and uploads the JSON artifact even when scanning fails. The observed failure with two findings was expected. The workflow is linked from the README. Merge protection is not verified and must be configured separately.

## Troubleshooting

- Terraform bucket creation and import failed on serviceusage.services.use. The authorised CLI successfully created and configured the bucket; storage Terraform remains an example.
- Organisation policy rejected 50% flow sampling. Reducing it to 20% resolved the restriction.
- Prowler visibility was limited, so the custom targeted scanner supplemented it.
- Vertex AI activation was denied. A separate Gemini API account was used for sanitised findings.
- Some Gemini models returned 404 or 503 errors. Gemini 3.1 Flash-Lite succeeded.
- GitHub Actions dependencies were upgraded; the final upgraded run outcome has not been independently confirmed.

## Security and operational limitations

The project is a learning demonstration, not production-ready. Remaining work includes reviewing and redacting screenshots before publication, validating all framework mappings, parameterising lab-specific configuration, confirming merge protection, confirming cloud cleanup and revoking temporary credentials. Raw reports, Terraform state and secrets should not be published. The repository remains private until publication review is complete.

## Related evidence

See [the practical evidence guide](evidence.md), [the workflow](../.github/workflows/security-scan.yml) and [GitHub Actions](https://github.com/Kha-cyber-IT/gcp-ai-cloud-security-automation/actions).
