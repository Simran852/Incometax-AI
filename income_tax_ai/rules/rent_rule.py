def validate_rent(
        rent_claimed,
        rent_verified):

    difference = abs(
        float(rent_claimed)
        -
        float(rent_verified)
    )

    if difference == 0:

        return {
            "rule":"Rent Check",
            "status":"PASS",
            "risk":0,
            "difference":difference,
            "message":"Rent matched."
        }

    return {
        "rule":"Rent Check",
        "status":"FAIL",
        "risk":25,
        "difference":difference,
        "message":
        f"Rent mismatch detected. Difference ₹{difference}"
    }