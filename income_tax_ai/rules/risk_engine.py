def calculate_risk(findings):

    score = 0

    for item in findings:

        risk = item.get(
            "risk",
            0
        )

        # Numeric risk values
        if isinstance(
            risk,
            (int, float)
        ):

            score += risk

        # String risk values
        elif risk == "HIGH":

            score += 30

        elif risk == "MEDIUM":

            score += 15

        elif risk == "LOW":

            score += 5

    # ---------------------------------
    # Risk Classification
    # ---------------------------------

    if score >= 50:

        level = "HIGH"

    elif score >= 20:

        level = "MEDIUM"

    else:

        level = "LOW"

    return {

        "risk_score": score,

        "risk_level": level
    }