
import datetime
print("========= SMART EXPENSE TRACKER ==========")

Amount = float(input("Enter expense amount: "))
Category = input("Enter category: ")
Description = input("Enter the description: ")
Date = input("Enter date(DD-MM-YY): ")

Date = datetime.datetime.strptime(Date, "%d-%m-%y").date()

print("\n---------- EXPENSE DETAILS ----------")
print("Amount: Rs.",Amount)
print("Category: ",Category)
print("Description: ",Description)
print("Date: ",Date)

print("\nExpense added successfully!")