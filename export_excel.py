# export_excel.py
# This file creates an Excel (.xlsx) file using the openpyxl library.
# openpyxl is not built into Python. Install it once with:
#     pip install openpyxl

from openpyxl import Workbook
from openpyxl.styles import Font


def export_to_excel(transactions, report, month):
    """Create an Excel file with 2 sheets: all transactions and the monthly report."""
    workbook = Workbook()

    # ---------- Sheet 1: All transactions ----------
    sheet1 = workbook.active
    sheet1.title = "Transactions"
    sheet1.append(["Date", "Type", "Category", "Amount", "Note"])

    for t in transactions:
        sheet1.append([t["date"], t["type"], t["category"], t["amount"], t["note"]])

    # Make the heading row bold.
    for cell in sheet1[1]:
        cell.font = Font(bold=True)

    # ---------- Sheet 2: Monthly report ----------
    sheet2 = workbook.create_sheet("Report " + month)
    sheet2.append(["Type", "Category", "Amount"])

    total_income = 0
    for category in report["income"]:
        amount = report["income"][category]
        sheet2.append(["Income", category, amount])
        total_income = total_income + amount

    total_expense = 0
    for category in report["expense"]:
        amount = report["expense"][category]
        sheet2.append(["Expense", category, amount])
        total_expense = total_expense + amount

    sheet2.append([])  # empty row
    sheet2.append(["", "Total Income", total_income])
    sheet2.append(["", "Total Expense", total_expense])
    sheet2.append(["", "Saved this month", total_income - total_expense])

    for cell in sheet2[1]:
        cell.font = Font(bold=True)

    file_name = "report_" + month + ".xlsx"
    workbook.save(file_name)
    return file_name
