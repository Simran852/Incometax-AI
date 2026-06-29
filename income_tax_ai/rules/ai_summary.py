def generate_summary(findings):

    summary = []

    for item in findings:

        summary.append(
            f"{item['rule']} : {item['status']} : {item['message']}"
        )

    return "\n".join(summary)