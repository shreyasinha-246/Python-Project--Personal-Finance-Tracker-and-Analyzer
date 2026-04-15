# analytics.py
# This file analyzes our transaction data
# It uses Pandas and NumPy to calculate spending by category

import pandas as pd
# Pandas helps us organize and analyze data like a spreadsheet

import numpy as np
# NumPy helps us do numerical calculations like totals and averages

import database as db
# import our database file to get transactions

def get_category_spending():
    # This function calculates total spending per category
    # Returns category names and their total amounts

    transactions = db.get_all_transactions()
    # get all records from MongoDB as a list

    if not transactions:
        return [], []
    # if no transactions exist return empty lists
    # so the chart doesn't crash on empty data

    df = pd.DataFrame(transactions)
    # DataFrame = like an Excel spreadsheet in Python
    # pd.DataFrame() converts our list of dictionaries into a table
    # each dictionary becomes one row in the table

    expenses = df[df["type"] == "Expense"]
    # filter only Expense rows
    # df["type"] == "Expense" checks each row's type column
    # like filtering an Excel sheet by a column value

    if expenses.empty:
        return [], []
    # if no expenses found return empty lists

    category_totals = expenses.groupby("category")["amount"].sum()
    # groupby("category") = group rows by their category
    # ["amount"].sum() = add up all amounts in each group
    # Example:
    # Food   → 200 + 300 = 500
    # Rent   → 5000
    # Transport → 150 + 200 = 350

    categories = list(category_totals.index)
    # .index gives us the category names as a list
    # Example: ["Food", "Rent", "Transport"]

    amounts = list(np.array(category_totals.values))
    # .values gives us the total amounts
    # np.array() converts to NumPy array for numerical operations
    # list() converts back to a simple Python list
    # Example: [500, 5000, 350]

    return categories, amounts
    # return both lists together
    # categories[0] matches amounts[0] → Food spent 500