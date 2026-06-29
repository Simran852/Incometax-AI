def validate_tds(
        itr_tds,
        ais_tds):

    difference = abs(
        float(itr_tds)
        -
        float(ais_tds)
    )

    if difference == 0:

        return {
            "rule":"TDS Check",
            "status":"PASS",
            "risk":0,
            "difference":difference,
            "message":"TDS matched."
        }

    return {
        "rule":"TDS Check",
        "status":"FAIL",
        "risk":20,
        "difference":difference,
        "message":
        f"TDS mismatch detected. Difference ₹{difference}"
    }