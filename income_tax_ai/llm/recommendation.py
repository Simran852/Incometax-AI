from llm.sarvam_client import (
    call_sarvam
)


def generate_recommendation(
        summary,
        risk_score,
        risk_level):

    prompt = f"""
You are a Senior Income Tax Officer.

Taxpayer Summary:

{summary}

Risk Score:
{risk_score}

Risk Level:
{risk_level}

Provide a concise report:

1. Executive Summary

2. Key Findings (max 5)

3. Recommended Action

4. Scrutiny Recommendation

Keep response under 300 words.
"""

    try:

        return call_sarvam(
            prompt
        )

    except Exception:

        return f"""
AI Assessment Report

Risk Score : {risk_score}

Risk Level : {risk_level}

Recommended Action:

Initiate scrutiny review.

Request supporting financial documents.

Verify source of funds.
"""