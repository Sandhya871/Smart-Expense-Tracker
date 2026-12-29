
import datetime

print("========= SMART EXPENSE TRACKER ==========")

expenses = []

# Sample expenses
expense1 = {
    "Amount": 150,
    "Category": "Food",
    "Description": "Lunch",
    "Date": "22-10-2026"
}

expense2 = {
    "Amount": 300,
    "Category": "Travel",
    "Description": "Bus fare",
    "Date": "23-10-2026"
}

expense3 = {
    "Amount": 500,
    "Category": "Shopping",
    "Description": "Clothes",
    "Date": "24-10-2026"
}

expenses.extend([expense1, expense2, expense3])

# User expense validation
Valid_Amount = False
Valid_date = False
Valid_Category = False
Valid_Description = False

try:
    Amount = float(input("Enter Amount: "))

    if Amount > 0:
        Valid_Amount = True
    else:
        print("Please enter a valid amount.")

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

# Add validated expense to the list
if Valid_Amount and Valid_Category and Valid_Description and Valid_date:

    new_expense = {
        "Amount": Amount,
        "Category": Category.strip().title(),
        "Description": Description.strip(),
        "Date": Date.strftime("%d-%m-%Y")
    }

    expenses.append(new_expense)
    print("\nExpense added successfully!")

# Display all expenses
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

# Category-wise expense summary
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

# Done Day 2
