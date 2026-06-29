def validate_salary(
        itr_salary,
        form16_salary):

    difference = abs(
        float(itr_salary)
        -
        float(form16_salary)
    )

    if difference == 0:

        return {
            "rule":"Salary Check",
            "status":"PASS",
            "risk":0,
            "difference":difference,
            "message":"Salary matched."
        }

    return {
        "rule":"Salary Check",
        "status":"FAIL",
        "risk":30,
        "difference":difference,
        "message":
        f"Salary mismatch detected. Difference ₹{difference}"
    }