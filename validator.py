def validate(data):
    errors = []

    # Rule 1: CET1 should match sum
    if data["CET1_Capital"] != (
        data["Issued_Share_Capital"] + data["Retained_Earnings"]
    ):
        errors.append("CET1 capital does not match components")

    # Rule 2: Mandatory fields
    for field in ["Issued_Share_Capital", "Retained_Earnings"]:
        if data[field] is None:
            errors.append(f"{field} is missing")

    return errors
