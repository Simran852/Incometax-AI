from llm.sarvam_client import (
    call_sarvam
)


def generate_notice(
        profile,
        approved_issues):

    issues = ""

    for issue in approved_issues:

        issues += f"""

Issue Number:
{issue.get('issue_id', 'N/A')}

Issue Type:
{issue['issue_name']}

Observation:
{issue['description']}

Risk Score:
{issue['risk']}
"""

    prompt = f"""
Draft an official Income Tax Department notice under Section 142(1) of the Income Tax Act, 1961.

Taxpayer Details:

PAN:
{profile.get('PAN')}

Name:
{profile.get('Name')}

Assessment Year:
{profile.get('Assessment Year')}

Approved Issues:

{issues}

Instructions:

Prepare a professional notice in the style of an Income Tax Business Application (ITBA) notice.

The notice must contain:

- INCOME TAX DEPARTMENT
- Government of India
- DIN
- F.No.
- Date
- Subject
- Taxpayer details
- Issue-wise observations
- Reasons for verification
- Documents required
- Compliance timeline of 15 days
- Consequences of non-compliance
- Assessing Officer signature block

Use formal Income Tax Department language.

Return ONLY the final notice.

Do not explain.

Do not provide reasoning.

Do not provide planning steps.

Do not discuss instructions.

Start directly with:

INCOME TAX DEPARTMENT
Government of India
"""

    try:

        response = call_sarvam(
            prompt
        )

        response = response.replace(
            "<DIN_PLACEHOLDER>",
            "Generated During Approval"
        )

        response = response.replace(
            "<FILE_NUMBER_PLACEHOLDER>",
            "AUTO-GENERATED"
        )

        response = response.replace(
            "<DATE_PLACEHOLDER>",
            "System Generated"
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

        if (
            "INCOME TAX DEPARTMENT"
            in response
        ):

            response = response[
                response.find(
                    "INCOME TAX DEPARTMENT"
                ):
            ]

        return response

    except Exception:

        return f"""
INCOME TAX DEPARTMENT
Government of India

DIN: Generated During Approval

F.No.: AUTO-GENERATED

Date: System Generated

Subject:
Notice under Section 142(1) of the Income Tax Act, 1961

To,

{profile.get('Name')}

PAN:
{profile.get('PAN')}

Assessment Year:
{profile.get('Assessment Year')}

During examination of the return of income and information available with the department, certain discrepancies requiring verification have been identified.

You are requested to furnish supporting documents and explanations regarding the discrepancies identified by the department.

You are required to comply within 15 days from receipt of this notice.

Failure to comply may attract proceedings under the Income Tax Act, 1961.

Yours faithfully,

The Assessing Officer
Income Tax Department
"""
