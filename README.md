# GCP Cloud Security and AI Automation

I built this practical project to develop my skills in cloud security, DevSecOps, AI security automation and governance, risk and compliance (GRC).

I deployed Google Cloud infrastructure using Terraform and the Google Cloud CLI, identified security weaknesses, applied improvements and automated security assessments and reporting.

[![GCP DevSecOps Security](https://github.com/Kha-cyber-IT/gcp-ai-cloud-security-automation/actions/workflows/security-scan.yml/badge.svg)](https://github.com/Kha-cyber-IT/gcp-ai-cloud-security-automation/actions/workflows/security-scan.yml)

## Results

| Assessment | Result |
|---|---|
| Initial Checkov scan | 26 passed, 5 failed |
| After remediation | 29 passed, 2 failed |
| Reduction in failed checks | 60% |
| Targeted live GCP checks | 13 passed out of 13 |
| GitHub Actions | Automatically reproduced the 2 outstanding findings |

## Tools

GCP, Terraform, Checkov, Prowler, Python, Bash, Gemini 3.1 Flash-Lite, Cloud Storage and GitHub Actions.

## Cloud architecture

![GCP cloud architecture: infrastructure, security automation and independent GitHub CI](docs/cloud-architecture.svg)

Terraform manages the network, firewall and VM. Cloud Storage was deployed using the Google Cloud CLI due to lab permissions. GitHub Actions checks infrastructure code separately from the live cloud and AI pipeline. The required security gate is configured on the protected main branch; two outstanding IaC findings still need review.

## Project workflow

Terraform → security scanning → remediation → live verification → compliance mapping → AI recommendations → automated reporting.

The GitHub workflow scans infrastructure code automatically on pushes and pull requests. The separate Cloud Shell pipeline performs live assessments and uploads reports to Cloud Storage.

## Documentation

- [Architecture and technical results](docs/project-report.md)
- [Practical evidence and screenshot guide](docs/evidence.md)
- [DevSecOps workflow](.github/workflows/security-scan.yml)
- [GitHub Actions results](https://github.com/Kha-cyber-IT/gcp-ai-cloud-security-automation/actions)
- [Related Azure DevSecOps project](https://github.com/Kha-cyber-IT/azure-devsecops-demo)

This is a learning project completed in a temporary cloud playground. Two IaC findings remain open, Prowler coverage was limited, and AI recommendations require human review. Passing selected checks does not establish full compliance.

**Author:** Khayelihle Shabangu
