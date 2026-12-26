#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"

def initialize_csv():
    # Agar CSV file pehle se nahi hai to headers ke saath nayi file banayega
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount", "Description"])

def add_expense():
    print("\n--- Add New Expense ---")
    date = input("Date enter karein (YYYY-MM-DD) [Aaj ke liye Enter dabayein]: ").strip()
    if not date:
        date = datetime.now().strftime("%Y-%m-%d")

    category = input("Category chunein (Food, Travel, Shopping, Bills, Other): ").strip().title()
    try:
        amount = float(input("Amount enter karein (₹): "))
    except ValueError:
        print("Invalid amount! Sirf number daalein.")
        return

    description = input("Short note/description likhein: ").strip()

    with open(FILE_NAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print(f"Expense saved: ₹{amount:.2f} under '{category}' on {date}!")

def view_expenses():
    print("\n--- All Recorded Expenses ---")
    if not os.path.exists(FILE_NAME):
        print("Abhi tak koi expense record nahi hai.")
        return

    with open(FILE_NAME, mode="r") as file:
        reader = csv.reader(file)
        rows = list(reader)

        if len(rows) <= 1:
            print("Abhi tak koi expense add nahi kiya gaya hai.")
            return

        total = 0
        print(f"{'Date':<12} | {'Category':<12} | {'Amount':<10} | {'Description'}")
        print("-" * 55)
        for row in rows[1:]:
            date, category, amount, desc = row
            amount_val = float(amount)
            total += amount_val
            print(f"{date:<12} | {category:<12} | ₹{amount_val:<9.2f} | {desc}")

        print("-" * 55)
        print(f"Total Kharcha: ₹{total:.2f}")

def category_summary():
    print("\n--- Category-wise Summary ---")
    if not os.path.exists(FILE_NAME):
        print("Koi data nahi mila.")
        return

    summary = {}
    with open(FILE_NAME, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            cat = row["Category"]
            amt = float(row["Amount"])
            summary[cat] = summary.get(cat, 0) + amt

    if not summary:
        print("Abhi tak koi expense nahi hai.")
        return

    for cat, total in summary.items():
        print(f"- {cat}: ₹{total:.2f}")

def main():
    initialize_csv()
    while True:
        print("\n=========================================")
        print("   Personal Expense Tracker (CSV)        ")
        print("=========================================")
        print("1. Add Expense")
        print("2. View All Expenses & Total")
        print("3. View Category-wise Summary")
        print("4. Exit")

        choice = input("Apna option chunein (1-4): ")

        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            category_summary()
        elif choice == '4':
            print("Data 'expenses.csv' me safe hai. Dhanyavaad!")
            break
        else:
            print("Galat option! Kripya 1 se 4 ke beech chunein.")

if __name__ == "__main__":
    main()

