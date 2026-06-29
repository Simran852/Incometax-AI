import requests

from config import SARVAM_API_KEY


def call_sarvam(prompt):

    url = "https://api.sarvam.ai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {SARVAM_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {

        "model": "sarvam-30b",

        "messages": [

            {
                "role": "system",
                "content": """
You are an Income Tax Notice Drafting Assistant.

Return ONLY the final answer.

Never explain your reasoning.

Never provide planning steps.

Never provide chain of thought.

Never provide internal analysis.

Never describe the prompt.

If asked to generate a notice,
return only the final notice.

If asked to generate a report,
return only the final report.
"""
            },

            {
                "role": "user",
                "content": prompt
            }
        ],

        "temperature": 0.1,

        "max_tokens": 3000
    }

    try:

        response = requests.post(
            url,
            headers=headers,
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        result = response.json()

        if (
            "choices" in result
            and
            len(result["choices"]) > 0
        ):

            message = result[
                "choices"
            ][0][
                "message"
            ]

            # Standard content
            content = message.get(
                "content"
            )

            if (
                content is not None
                and
                str(content).strip()
            ):

                return str(
                    content
                ).strip()

            # Some Sarvam models return text here
            reasoning = message.get(
                "reasoning_content"
            )

            if (
                reasoning is not None
                and
                str(reasoning).strip()
            ):

                return str(
                    reasoning
                ).strip()

        return "No response received from Sarvam."

    except requests.exceptions.Timeout:

        return "Sarvam API timeout."

    except requests.exceptions.HTTPError as e:

        return (
            f"HTTP Error {e.response.status_code}: "
            f"{e.response.text[:500]}"
        )

    except Exception as e:

        return (
            f"Sarvam Error: {str(e)}"
        )