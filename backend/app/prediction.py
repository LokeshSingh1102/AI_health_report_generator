def predict_risk(
    glucose,
    haemoglobin,
    cholesterol,
    bmi
):
    score = 0

    if glucose > 140:
        score += 1

    if haemoglobin < 12:
        score += 1

    if cholesterol > 240:
        score += 1

    if bmi > 30:
        score += 1

    if score >= 3:
        return "High Risk"

    elif score >= 1:
        return "Medium Risk"

    return "Low Risk"