def build_investigation_report(findings):

    report = []

    issue_no = 1

    for item in findings:

        if item["status"] == "FAIL":

            report.append({

                "issue_id": issue_no,

                "issue_name": item["rule"],

                "description": item["message"],

                "risk": item["risk"],

                "status": "PENDING",

                "accepted": False

            })

            issue_no += 1

    return report