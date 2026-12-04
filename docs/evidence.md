# Practical evidence guide

The following 27 screenshots were collected during the lab. The original evidence archive is retained locally. Images may contain temporary account or project identifiers; review and redact them before adding them to a public repository. The explanations below describe the observed results, not a claim of full compliance.

| Evidence filename | What it demonstrates |
|---|---|
| `01-terraform-installation.png` | Terraform executable verified. |
| `02-terraform-initialization.png` | Google provider installed and configuration validated. |
| `03-terraform-network-plan.png` | Reviewed plan for two network resources. |
| `04-terraform-network-deployment.png` | VPC and subnet deployed. |
| `05-firewall-security-deployment.png` | Restricted internal HTTPS firewall deployed with logging. |
| `06-terraform-vm-deployment-and-security.png` | Shielded VM deployed; private networking and boot security verified. |
| `07-cloud-storage-security.png` | Bucket access protection and versioning verified through gcloud. |
| `08-checkov-installation.png` | Checkov installed. |
| `09-checkov-initial-security-scan.png` | Baseline: 26 passed, 5 failed. |
| `10-network-security-remediation.png` | Subnet update succeeded after adjusting sampling to comply with organisation policy. |
| `11-vm-ssh-security-remediation.png` | Project-wide SSH keys blocked. |
| `12-checkov-remediation-results.png` | Rescan: 29 passed, 2 failed; 60% fewer failed checks. |
| `13-live-network-security-verification.png` | Flow Logs enabled at 20% and Private Google Access enabled. |
| `14-prowler-installation.png` | Prowler installed. |
| `15-prowler-live-security-assessment.png` | 118 checks executed; limited visibility, not proof of zero risk. |
| `16-prowler-security-report-storage.png` | Prowler reports and compliance files uploaded to bucket. |
| `17-prowler-automated-findings-analysis.png` | Manual assessment record identified; automated coverage restricted. |
| `18-automated-live-cloud-security-scan.png` | Custom scanner verified 13 selected checks; JSON uploaded. |
| `19-automated-compliance-mapping.png` | Indicative ISO 27001 and NIST mappings generated. |
| `20-gemini-sdk-installation.png` | Google Gen AI SDK installed. |
| `21-gemini-ai-security-analysis.png` | Sample AI inference succeeded; output required human review. |
| `22-ai-targeted-security-remediation.png` | AI analysed the two remaining IaC findings. |
| `23-automated-security-pipeline.png` | Single-command pipeline completed and five reports uploaded. |
| `24-github-commit-push-and-workflow-trigger.png` | Source pushed; CI triggered automatically. |
| `25-github-security-gate-results.png` | CI scan failed and artifact upload succeeded. |
| `26-github-automated-security-findings.png` | CI independently reproduced 29 passed and 2 failed checks. |
| `27-updated-devsecops-workflow.png` | Updated workflow pushed; final run outcome not established by this screenshot. |

## Results and further reading

See the [technical report](project-report.md) for architecture, findings, remediation, limitations and the distinction between live scanning and CI. See [GitHub Actions](https://github.com/Kha-cyber-IT/gcp-ai-cloud-security-automation/actions) for workflow executions. The raw security reports are retained offline and should not be published without review.
