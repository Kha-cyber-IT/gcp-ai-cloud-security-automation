#!/bin/bash
set -euo pipefail

cd "$(dirname "$0")/.."

BUCKET="gs://kkgcplabs01-047-security-reports"
RUN_ID=$(date -u +%Y%m%d-%H%M%S)

mkdir -p reports

echo "=========================================="
echo "GCP AUTOMATED SECURITY PIPELINE"
echo "Run ID: $RUN_ID"
echo "=========================================="

echo "[1/6] Running Checkov security scan..."

SCAN_EXIT=0
~/security-tools/bin/checkov -d . \
  --framework terraform \
  -o json > reports/checkov-findings.json \
  || SCAN_EXIT=$?

if [ "$SCAN_EXIT" -gt 1 ]; then
    echo "Checkov execution failed."
    exit "$SCAN_EXIT"
fi

echo "[2/6] Extracting failed security checks..."

python3 - <<'PY'
import json

with open("reports/checkov-findings.json") as f:
    data = json.load(f)

reports = data if isinstance(data, list) else [data]
findings = []

for report in reports:
    if "results" not in report:
        raise ValueError("Invalid Checkov report")
    for check in report["results"].get("failed_checks", []):
        findings.append({
            "check_id": check["check_id"],
            "description": check["check_name"],
            "status": "FAIL"
        })

with open("reports/failed-findings.json", "w") as f:
    json.dump(findings, f, indent=2)

print("Outstanding findings:", len(findings))
PY

echo "[3/6] Scanning live GCP infrastructure..."

python3 scripts/cloud_security_scanner.py

echo "[4/6] Mapping compliance controls..."

python3 scripts/compliance_mapper.py

echo "[5/6] Running Gemini AI analysis..."

rm -f reports/ai-security-analysis.md

if ~/gemini-env/bin/python scripts/ai_security_analyst.py \
    > reports/ai-execution.log 2>&1; then
    echo "AI analysis completed."
else
    echo "AI unavailable. Continuing core pipeline."
    echo "AI analysis unavailable; manual review required." \
      > reports/ai-security-analysis.md
fi

echo "[6/6] Uploading security reports..."

gcloud storage cp \
    reports/checkov-findings.json \
    reports/failed-findings.json \
    reports/live-security-scan.json \
    reports/compliance-report.json \
    reports/ai-security-analysis.md \
    "$BUCKET/automated-scans/$RUN_ID/"

echo "=========================================="
echo "SECURITY PIPELINE COMPLETED"
echo "Reports: $BUCKET/automated-scans/$RUN_ID/"
echo "=========================================="
echo "Review failed and unknown checks before deployment."
