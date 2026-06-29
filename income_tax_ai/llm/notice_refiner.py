from llm.sarvam_client import (
    call_sarvam
)


def refine_notice(
        draft_notice,
        feedback):

    prompt = f"""
You are a Senior Assessing Officer
of the Income Tax Department, Government of India.

Current Notice:

{draft_notice}

Assessing Officer Feedback:

{feedback}

Instructions:

1. Apply all feedback provided.

2. Preserve legal and formal language.

3. Keep the notice professional.

4. Update requested documents if needed.

5. Update discrepancy details if required.

6. Maintain proper notice structure.

7. Return the complete revised notice.

IMPORTANT:

Return plain text only.

Do NOT use markdown.

Do NOT use ** symbols.

Do NOT use # headings.

Do NOT use bullet formatting.

Do NOT use tables.

Do NOT summarize.

Generate the revised notice exactly as it would appear
in an official government document.

Return only the final revised notice.
"""

    try:

        response = call_sarvam(
            prompt
        )

        response = response.replace(
            "**",
            ""
        )

        response = response.replace(
            "###",
            ""
        )

        response = response.replace(
            "##",
            ""
        )

        response = response.replace(
            "#",
            ""
        )

        return response

    except Exception:

        return """
REFINED NOTICE

Subject:
Additional Information Required

During further examination of the case,
additional clarification has been requested
from the taxpayer.

Documents Required:

1. Salary supporting documents

2. Property transaction details

3. Bank statements

4. Investment proofs

5. Source of funds declaration

The taxpayer is requested to furnish
the above documents within the
specified timeline.

Failure to comply may attract
proceedings under the Income Tax Act, 1961.

Assessing Officer
Income Tax Department
"""