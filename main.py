import datetime
print("========= SMART EXPENSE TRACKER ==========")

Valid_Amount = False
Valid_date = False

try:
    Amount = float(input("Enter Amount :"))
    if(Amount > 0):

        Valid_Amount = True
        Category = input("Enter category: ")
        if Category.strip():
            Description = input("Enter the description: ")
        else:
            print("Category cannot be empty!")
            Valid_Amount = False
    else:
        print("Please Enter a Valid Amount")
       
except ValueError:
    print("Please Enter a Valid Amount")

if Valid_Amount:
    Date = input("Enter date (DD-MM-YYYY): ")

    try:
        
        Date = datetime.datetime.strptime(Date, "%d-%m-%Y").date()
        Valid_date = True
      
    except ValueError:
        print("Please Enter a Valid Date")
            
if Valid_Amount and Valid_date:
    print("\n===============================================")
    print("Amount : Rs.",Amount)
    print("Category :",Category)
    print("Description :",Description)
    print("Date :",Date)
    print("========== Expense added successfully! ===========")

