# DAY 3

import csv
import os
import datetime

print("========= SMART EXPENSE TRACKER ==========")

FILE_NAME = "expenses.csv"

# Step 1: Create CSV file with headings if it doesn't exist
if not os.path.exists(FILE_NAME) or os.path.getsize(FILE_NAME) == 0:

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Amount",
            "Category",
            "Description",
            "Date"
        ])

    print("Expense file created successfully!")


# Step 2: Load existing expenses from CSV
expenses = []

with open(FILE_NAME, "r", newline="") as file:

    reader = csv.DictReader(file)

    for row in reader:

        # Skip empty or repeated header rows
        if not row["Amount"] or row["Amount"].strip() == "Amount":
            continue

        try:
            expense = {
                "Amount": float(row["Amount"]),
                "Category": row["Category"],
                "Description": row["Description"],
                "Date": row["Date"]
            }

            expenses.append(expense)

        except (ValueError, TypeError):
            print("Skipping invalid expense record:", row)


print("\nExisting expenses loaded:", len(expenses))


# Step 3: Validate new expense
Valid_Amount = False
Valid_Category = False
Valid_Description = False
Valid_date = False

try:
    Amount = float(input("\nEnter Amount: "))

    if Amount > 0:
        Valid_Amount = True
    else:
        print("Please enter a valid positive amount.")

except ValueError:
    print("Please enter a valid numeric amount.")


# Category validation
if Valid_Amount:

    Category = input("Enter category: ")

    if Category.strip():
        Valid_Category = True
    else:
        print("Category cannot be empty!")


# Description validation
if Valid_Category:

    Description = input("Enter description: ")

    if Description.strip():
        Valid_Description = True
    else:
        print("Description cannot be empty!")


# Date validation
if Valid_Amount and Valid_Category and Valid_Description:

    Date = input("Enter date (DD-MM-YYYY): ")

    try:
        Date = datetime.datetime.strptime(
            Date, "%d-%m-%Y"
        ).date()

        Valid_date = True

    except ValueError:
        print("Please enter a valid date.")


# Step 4: Save new expense to CSV
if Valid_Amount and Valid_Category and Valid_Description and Valid_date:

    new_expense = {
        "Amount": Amount,
        "Category": Category.strip().title(),
        "Description": Description.strip(),
        "Date": Date.strftime("%d-%m-%Y")
    }

    with open(FILE_NAME, "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            new_expense["Amount"],
            new_expense["Category"],
            new_expense["Description"],
            new_expense["Date"]
        ])

    expenses.append(new_expense)

    print("\nExpense added and saved successfully!")

else:
    print("\nNew expense was not saved.")


# Step 5: Display all expenses
print("\n========== ALL EXPENSES ==========")

Total_Expenses = 0

for expense in expenses:

    print("\nAmount: Rs.", expense["Amount"])
    print("Category:", expense["Category"])
    print("Description:", expense["Description"])
    print("Date:", expense["Date"])
    print("--------------------------")

    Total_Expenses += expense["Amount"]


print("\nTotal Expenses: Rs.", Total_Expenses)


# Step 6: Category-wise expense summary
category_totals = {}

for expense in expenses:

    category = expense["Category"]
    amount = expense["Amount"]

    if category in category_totals:
        category_totals[category] += amount

    else:
        category_totals[category] = amount


print("\n========== CATEGORY-WISE SUMMARY ==========")

for category, total in category_totals.items():

    print(category, ": Rs.", total)

# Step 7 : Searching By Category

print("\n========== SEARCH EXPENSES ==========")

search_category = input("Enter the Search Category: ").strip()
search_total = 0
found = False

for expense in expenses:

    if search_category.lower() == expense["Category"].lower():

        found = True  # Important: mark that a match was found

        print("\nAmount:", expense["Amount"])
        print("Category:", expense["Category"])
        print("Description:", expense["Description"])
        print("Date:", expense["Date"])

        search_total += expense["Amount"]


if found:
    print("\nTotal expenses:", search_total)

else:
    print("No expenses found for this category.")