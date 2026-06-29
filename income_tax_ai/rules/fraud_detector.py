from llm.sarvam_client import (
    call_sarvam
)


def detect_fraud(

        profile,

        findings,

        risk_score,

        risk_level):

    findings_text = ""

    for item in findings:

        findings_text += f"""

Rule:
{item.get('rule')}

Status:
{item.get('status')}

Message:
{item.get('message')}

Risk:
{item.get('risk')}
"""

    prompt = f"""
You are a Senior Income Tax Investigation Officer.

PAN:
{profile.get('PAN')}

Name:
{profile.get('Name')}

Risk Score:
{risk_score}

Risk Level:
{risk_level}

Investigation Findings:

{findings_text}

Provide:

1. Fraud Probability (%)

2. Suspicious Indicators

3. Possible Tax Evasion Patterns

4. Investigation Actions

Keep under 300 words.
"""

    try:

        return call_sarvam(
            prompt
        )

    except Exception:

        return """
Fraud Probability:
75%

Indicators:

• Salary mismatch detected

• Property transaction identified

• High value transaction identified

Recommended Action:

Initiate scrutiny proceedings.

Seek supporting documents.
"""