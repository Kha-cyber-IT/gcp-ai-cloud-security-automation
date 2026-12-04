import os
import json
from pathlib import Path
from google import genai

findings = json.loads(
    Path("reports/failed-findings.json").read_text()
)

output = Path("reports/ai-security-analysis.md")

if not findings:
    output.write_text("No failed IaC checks detected.")
    print("No failed checks. AI analysis not required.")
    raise SystemExit(0)

client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"]
)

prompt = f"""
Act as a Google Cloud security analyst.

Analyse only these failed IaC security checks:

{json.dumps(findings, indent=2)}

For each finding provide:
1. Check ID
2. Risk severity and business impact
3. GCP-specific remediation recommendation
4. Relevant ISO 27001:2022 control
5. Relevant NIST CSF 2.0 control

Requirements:
- Use GCP services only.
- Do not use outdated NIST CSF 1.1 controls.
- Distinguish CSEK from CMEK encryption.
- Flag uncertain compliance mappings.
- Consider restricted sandbox permissions.
- Do not claim remediation has been deployed.
- Require human approval before changes.
- Maximum 250 words.
"""

try:
    response = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=prompt
    )

    if not response.text:
        raise ValueError("Empty AI response")

    output.write_text(response.text)

    print("AI SECURITY RISK ANALYSIS")
    print("=" * 50)
    print("Failed checks analysed:", len(findings))
    print(response.text)
    print("\nAI report generated successfully.")

except Exception as error:
    print("AI analysis unavailable:", type(error).__name__)
    raise SystemExit(1)
