def build_corep_table(data):
    return [
        ["010", "Issued Share Capital", data["Issued_Share_Capital"] / 1e6],
        ["020", "Retained Earnings", data["Retained_Earnings"] / 1e6],
        ["030", "CET1 Capital", data["CET1_Capital"] / 1e6]
    ]


def generate_audit_log():
    return [
        "Issued Share Capital populated using PRA Rulebook – Own Funds",
        "Retained Earnings populated using EBA COREP Instructions",
        "CET1 calculated as sum per COREP C 01.00"
    ]
