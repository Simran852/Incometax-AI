def validate_high_value_transaction(
        transaction_amount,
        declared_income):

    if transaction_amount <= 0:

        return {

            "rule":
                "High Value Transaction Check",

            "status":
                "PASS",

            "risk":
                0,

            "message":
                "No high value transaction found."
        }

    ratio = transaction_amount / max(
        declared_income,
        1
    )

    if ratio >= 2:

        return {

            "rule":
                "High Value Transaction Check",

            "status":
                "FAIL",

            "risk":
                30,

            "message":
    f"""
High value transaction detected.

Transaction Amount:
₹{transaction_amount:,.0f}

Declared Income:
₹{declared_income:,.0f}

Transaction value significantly exceeds
declared income.

Source verification recommended.
"""
        }

    return {

        "rule":
            "High Value Transaction Check",

        "status":
            "PASS",

        "risk":
            5,

        "message":
            "Transaction appears reasonable."
    }