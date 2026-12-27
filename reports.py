# reports.py
# This file does the calculations: total balance and monthly report.
# It does not read files or ask the user anything. It only does maths.


def calculate_balance(transactions):
    """Return total income, total expense and balance."""
    total_income = 0
    total_expense = 0

    for t in transactions:
        if t["type"] == "income":
            total_income = total_income + t["amount"]
        else:
            total_expense = total_expense + t["amount"]

    balance = total_income - total_expense
    return total_income, total_expense, balance


def monthly_report(transactions, month):
    """
    Make a report for one month, for example month = "2026-12".
    Returns a dictionary like:
        {"income": {"Salary": 20000}, "expense": {"Food": 1500, "Travel": 300}}
    """
    report = {"income": {}, "expense": {}}

    for t in transactions:
        # Date is stored like "2026-12-27". The first 7 letters are "2026-12".
        if t["date"][:7] != month:
            continue  # skip transactions from other months

        t_type = t["type"]
        category = t["category"]

        # If we have not seen this category yet, start it at 0.
        if category not in report[t_type]:
            report[t_type][category] = 0

        report[t_type][category] = report[t_type][category] + t["amount"]

    return report
