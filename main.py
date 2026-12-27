# main.py
# This is the file you run. It shows a menu and talks to the user.
# It uses the other three files to save data, calculate and export.

from datetime import datetime, date

from storage import load_transactions, save_transaction
from reports import calculate_balance, monthly_report


def ask_date():
    """Ask for a date. Press Enter to use today's date."""
    while True:
        text = input("Date (YYYY-MM-DD) or press Enter for today: ").strip()
        if text == "":
            return str(date.today())
        try:
            # strptime checks the date is real, e.g. 2026-02-30 will fail.
            datetime.strptime(text, "%Y-%m-%d")
            return text
        except ValueError:
            print("Wrong date. Example: 2026-12-27")


def ask_amount():
    """Ask for an amount and make sure it is a positive number."""
    while True:
        text = input("Amount: ").strip()
        try:
            amount = float(text)
            if amount <= 0:
                print("Amount must be more than 0.")
            else:
                return amount
        except ValueError:
            print("Please type a number, for example 250 or 99.50")


def add_transaction(t_type):
    """Ask the user for details and save one income or expense."""
    print("\n--- Add " + t_type + " ---")
    entry_date = ask_date()

    category = input("Category (e.g. Food, Travel, Salary): ").strip().title()
    if category == "":
        category = "Other"

    amount = ask_amount()
    note = input("Note (optional): ").strip()

    transaction = {
        "date": entry_date,
        "type": t_type,
        "category": category,
        "amount": amount,
        "note": note,
    }
    save_transaction(transaction)
    print("Saved!")


def show_balance():
    transactions = load_transactions()
    income, expense, balance = calculate_balance(transactions)
    print("\n--- Total Balance ---")
    print("Total Income : Rs.", round(income, 2))
    print("Total Expense: Rs.", round(expense, 2))
    print("Balance      : Rs.", round(balance, 2))


def ask_month():
    """Ask for a month. Press Enter to use the current month."""
    while True:
        text = input("Month (YYYY-MM) or press Enter for this month: ").strip()
        if text == "":
            return str(date.today())[:7]
        try:
            datetime.strptime(text, "%Y-%m")
            return text
        except ValueError:
            print("Wrong month. Example: 2026-12")


def show_monthly_report():
    month = ask_month()
    transactions = load_transactions()
    report = monthly_report(transactions, month)

    print("\n--- Report for " + month + " ---")

    if len(report["income"]) == 0 and len(report["expense"]) == 0:
        print("No data for this month.")
        return

    print("Income:")
    for category in report["income"]:
        print("  ", category, ": Rs.", round(report["income"][category], 2))

    print("Expense:")
    for category in report["expense"]:
        print("  ", category, ": Rs.", round(report["expense"][category], 2))


def export_report():
    # We import here so the app still works even if openpyxl is not installed.
    # Only this option needs openpyxl.
    try:
        from export_excel import export_to_excel
    except ImportError:
        print("openpyxl is not installed. Run this command first:")
        print("    pip install openpyxl")
        return

    month = ask_month()
    transactions = load_transactions()
    report = monthly_report(transactions, month)
    file_name = export_to_excel(transactions, report, month)
    print("Excel file created:", file_name)


def main():
    while True:
        print("\n===== Expense Tracker =====")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. Show Total Balance")
        print("4. Show Monthly Report")
        print("5. Export Report to Excel")
        print("6. Exit")

        choice = input("Choose (1-6): ").strip()

        if choice == "1":
            add_transaction("income")
        elif choice == "2":
            add_transaction("expense")
        elif choice == "3":
            show_balance()
        elif choice == "4":
            show_monthly_report()
        elif choice == "5":
            export_report()
        elif choice == "6":
            print("Bye!")
            break
        else:
            print("Please choose a number from 1 to 6.")


# This line means: run main() only when this file is run directly.
if __name__ == "__main__":
    main()
