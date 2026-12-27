# Expense Tracker (Python)

A simple command-line app to track daily income and expenses. You can see your
total balance, view a monthly report by category, and export the report to Excel.
All data is saved in a CSV file, so nothing is lost when you close the app.

I built this project as a BCA student to practise Python basics: functions,
loops, dictionaries, file handling and error handling.

## Features

- Add **income** or **expense** with date, category, amount and an optional note
- Show **total balance** (total income − total expense)
- Show a **monthly report** grouped by category (e.g. Food: Rs. 1500, Travel: Rs. 300)
- **Saves data** automatically in `transactions.csv`
- **Export to Excel** (`report_YYYY-MM.xlsx`) with two sheets: all transactions and the monthly report
- **Input checking**: wrong dates, text in the amount field or negative amounts are rejected with a friendly message

## Project Structure

```
expense-tracker/
├── main.py           # Menu and user input (run this file)
├── storage.py        # Save and load data from the CSV file
├── reports.py        # Calculate balance and monthly report
├── export_excel.py   # Create the Excel file using openpyxl
├── requirements.txt  # External library needed (openpyxl)
└── README.md
```

## How to Run

1. Install Python 3 (3.8 or newer).
2. Open a terminal in the `expense-tracker` folder.
3. Install the Excel library (only needed once):
   ```
   pip install -r requirements.txt
   ```
4. Run the app:
   ```
   python main.py
   ```
5. Choose an option from the menu:
   ```
   ===== Expense Tracker =====
   1. Add Income
   2. Add Expense
   3. Show Total Balance
   4. Show Monthly Report
   5. Export Report to Excel
   6. Exit
   ```

Tip: Press Enter at the date or month question to use today's date or the current month.

## Example

```
--- Total Balance ---
Total Income : Rs. 20000.0
Total Expense: Rs. 800.0
Balance      : Rs. 19200.0

--- Report for 2026-12 ---
Income:
   Salary : Rs. 20000.0
Expense:
   Food : Rs. 500.0
```

## What I Learned

- **Splitting code into files (modules)**: each file has one job, which makes the code easier to read and fix.
- **Functions**: writing small, reusable pieces of code with clear names.
- **Loops and conditions**: `while True` for the menu, `for` loops for totals, `if/elif/else` for choices.
- **Dictionaries**: storing each transaction as key–value pairs, and grouping totals by category.
- **File handling with CSV**: using Python's built-in `csv` module to read and append data.
- **Error handling**: using `try/except` so wrong input doesn't crash the program.
- **Dates**: using the `datetime` module to check that a date is valid.
- **Using an external library**: installing `openpyxl` with pip and creating Excel files.

## Future Improvements

- Delete or edit a transaction
- Set a monthly budget and warn when spending crosses it
- Add a chart of spending by category
- Build a GUI with Tkinter
