import csv
from datetime import datetime

FILE_NAME = "expenses.csv"
def add_expense():
    amount = float(input("Enter amount:"))
    category = input("Enter category (food/Travel/etc):")
    note = input("Enter note:")
    date = datetime.now().strftime("%Y-%m-%d")
    with open(FILE_NAME,mode="a",newline="")as file:
        writer = csv.writer(file)
        writer.writerow([date,amount,category,note])
    print("Expense added successfully!✔️")
def menu():
    print("\n--- Expense Tracker ---")
    print("1. Add Expense")
    print("2. View Expense & Total")
    print("3. Category wise summary")
    print("4. Exit")
def view_expenses():
    total=0
    print("\n--- All Expenses ---")
    try:
        with open(FILE_NAME,mode="r")as file:
            reader = csv.reader(file)
            for row in reader:
                if row: 
                    date,amount,category,note= row
                    print(f"{date} |{amount}|{category}|{note}")
                    total += float(amount)
                    print("\n Total Expense:",total)
    except FileNotFoundError:
        print("NO Expense found.")
def category_summary():
    summary = {}
    try:
        with open(FILE_NAME, mode="r")as file:
            reader = csv.reader(file)
            for row in reader:
                if row:
                    _, amount,category, _ = row
                    amount = float(amount)
                    if category in summary:
                        summary[category]+=amount
                    else:
                        summary[category]=amount
        print("\n ---Category wise Expense ---")
        for cat,toal in summary.items():
            print(f"{cat}: {toal}")
    except FileNotFoundError:
        print("No expenses found.")
while True:
    menu()
    choice = input ("choose an option:")

    if choice == "1":
        add_expense()
    elif choice =="2":
        view_expenses()
    elif choice =="3":
        category_summary()
    elif choice =="4":
        print("Goodbye!👋")
        break
    else:
        print("Invalid choice!")
