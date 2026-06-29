def validate_property_transaction(
        property_value,
        declared_income):

    if property_value <= 0:

        return {

            "rule": "Property Transaction Check",

            "status": "PASS",

            "risk": "LOW",

            "message":
                "No property transaction found."
        }

    ratio = property_value / max(
        declared_income,
        1
    )

    if ratio >= 2:

        return {

            "rule":
                "Property Transaction Check",

            "status":
                "FAIL",

            "risk":
                    30,

            "message":
    f"""
Property transaction detected.

Property Value:
₹{property_value:,.0f}

Declared Income:
₹{declared_income:,.0f}

Property transaction significantly exceeds
declared income.

Verification recommended.
"""
        }

    return {

        "rule":
            "Property Transaction Check",

        "status":
            "PASS",

        "risk":
                5,

        "message":
            "Property transaction appears reasonable."
    }