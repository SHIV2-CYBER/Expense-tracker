# storage.py
# This file saves and loads transactions from a CSV file.
# A CSV file is a simple text file where each line is one row
# and values are separated by commas. Excel can open it too.

import csv
import os

FILE_NAME = "transactions.csv"
COLUMNS = ["date", "type", "category", "amount", "note"]


def load_transactions():
    """Read all transactions from the CSV file and return them as a list."""
    transactions = []

    # If the file does not exist yet, there is no data. Return an empty list.
    if not os.path.exists(FILE_NAME):
        return transactions

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            # CSV stores everything as text, so convert amount back to a number.
            row["amount"] = float(row["amount"])
            transactions.append(row)

    return transactions


def save_transaction(transaction):
    """Add one new transaction to the end of the CSV file."""
    file_is_new = not os.path.exists(FILE_NAME)

    # "a" means append: add to the end without deleting old data.
    with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=COLUMNS)

        # Write the heading row only the first time the file is created.
        if file_is_new:
            writer.writeheader()

        writer.writerow(transaction)
