def validate_interest(
        itr_interest,
        ais_interest):

    difference = abs(
        float(itr_interest)
        -
        float(ais_interest)
    )

    if difference == 0:

        return {
            "rule":"Interest Check",
            "status":"PASS",
            "risk":0,
            "difference":difference,
            "message":"Interest matched."
        }

    return {
        "rule":"Interest Check",
        "status":"FAIL",
        "risk":15,
        "difference":difference,
        "message":
        f"Interest mismatch detected. Difference ₹{difference}"
    }