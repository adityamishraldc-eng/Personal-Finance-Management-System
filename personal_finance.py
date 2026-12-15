import json
import os
from datetime import datetime
import re
from textwrap import indent

FILE_NAME="finance_data.json"

# Load Data
def load_data():
    if os.path.exists(FILE_NAME):
        try:
            with open (FILE_NAME,"r") as file:
                return json.load(file)
        except (json.JSONDecodeError,OSError):
            return {"transactions":[],"budget":0}
    return {"transactions":[],"budget":0}

#save Data
def save_data():
    with open (FILE_NAME,"w") as file:
        json.dump(data,file,indent=4)
data=load_data()
transactions=data["transactions"]

#Add Transaction
def add_transaction():
    print("\n1.Income")
    print("2.Expense")
    choice=int(input("Select Type:= "))
    if choice==1:
        transaction_type="Income"
    elif choice==2:
        transaction_type="Expense"
    else:
        print("Invalid choice...")
        return
    try:
        amount=float(input("Enter Amount:= "))
        if amount<=0:
            print("Amount must be greater than zero..")
            return
    except ValueError:
        print("Please Enter valid Amount.")
        return

    category=input("Enter Category:= ").strip()
    description=input("Enter Discription:= ").strip()
    if not category or not description:
        print("Category and Description can not be empty..")
        return

    transaction={
        "id":len(transactions)+1,
        "type":transaction_type,
        "amount":amount,
        "category":category,
        "description":description,
        "date":datetime.now().strftime("%y-%m-%d")
    }
    transactions.append(transaction)
    save_data()

    print("Transaction Added Successfully..")

# View Transaction
def view_transactions():
    if not transactions:
        print("No Transaction Found..")
        return
    for item in transactions:
        print("\nTransaction ID: ",item["id"])
        print("Type:",item["type"])
        print("Amount:",item["amount"])
        print("Category:",item["category"])
        print("Description:",item["description"])
        print("Date:",item["date"])

# Financial Summry
def financial_summry():
    income=sum(
        item["amount"]
        for item in transactions
        if item["type"]=="Income"
    )
    expense=sum(
        item["amount"]
        for item in transactions
        if item["type"]=="Expense"
    )
    balance=income-expense

    print("\n===FINANCIAL SUMMARY===")
    print("Total Income:= ",income)
    print("Total Expense:= ",expense)
    print("Current Balance:= ",balance)

# Category Report
def category_report():
    category_totals={}
    for item in transactions:
        if item["type"]=="Expense":
            category=item["category"]
            category_totals[category]=(
                category_totals.get(category,0)+item["amount"]
            )
    if not category_totals:
        print("NoE Expense Found")
        return
    print("===Category Report===")

    for category,amount in category_totals.item():
        print(category,":",amount)

# Search Transaction

def search_transaction():
    keyword=input("Enter Category Or Description:").lower()
    found=False

    for item in transactions:
        if (keyword in item["category"].lower() or keyword in item["description"].lower()):

          print(item)
        found=True
    if not found:
        print("Transaction Not Found..")

# Delete Transaction
def delete_transaction():
    try:
        transactions_id=int(input("Enter Transaction ID:= "))
    except ValueError:
        print("Invalid ID...")
        return
    for item in transactions:
        if item["id"]==transactions_id:
            transactions.remove(item)
            save_data()
            print("Transaction Deleted Successfully")
            return
    print("Transaction not Found...")

# Monthly Report
def monthly_report():
    month=input("Enter Month (YYYY-MM):= ")

    if len(month)!=7 or month[4]!="-":
        print("Invalid Month Formate")
        return

    try:
        datetime.strptime(month,"%y-%m")
    except ValueError:
        print("Invalid Month")
        return

    monthly_data=[
        item for item in transactions
        if item["date"].startswith(month)
    ]
    income=sum(
        item["amount"] for item in monthly_data
        if item["type"]=="Income"
    )
    expense=sum(
        item["amount"] for item in monthly_data
        if item["type"]=="Expense"
    )

    print("\n===MONTHLY REPORT===")
    print("Month: ",month)
    print("Income: ",income)
    print("Expense: ",expense)
    print("Balance: ",income-expense)

#Set Monthly Budget
def set_budget():
    try:
        budget=float(input("Enter Monthly Budget: "))
        if budget<=0:
            print("Budget must be greater than zero!")
            return
    except ValueError:
        print("Invalid Budget")
        return

    data["budget"]=budget
    save_data()

    print("Monthly Budget Set Successfully!")

# Check Budget 
def check_budget():
    budget=data["budget"]
    if budget<=0:
        print("Please Set Your Budget First")
        return
    current_month=datetime.now().strftime("%y-%m")

    expense=sum(
        item["amount"] for item in transactions
        if item ["type"]=="Expense" and item["date"].startswith(current_month)
    )

    print("Monthly Budget:",budget)
    print("total Expense:",expense)
    print("Remaining Budget:",budget-expense)
    if expense>budget:
        print("Warning! Budget Exceeded!")
    else:
        print("You are Within your Budget!")

# Main Menu
while True:
    print("\n===MAIN MENU===")
    print("1.Add Transaction")
    print("2.View Transaction")
    print("3.Financial Summary")
    print("4.Category Report")
    print("5.Search Transaction")
    print("6.Delete Transaction")
    print("7.Monthly Report")
    print("8.Set Monthly Budget")
    print("9.check Budget")
    print("10.Exit")

    try:
        choice=int(input("\nEnter Your Choice:= "))
    except ValueError:
        print("Please Enter a Number!")
        continue

    if choice==1:
        add_transaction()
    elif choice==2:
        view_transactions()
    elif choice==3:
        financial_summry()
    elif choice==4:
        category_report()
    elif choice==5:
        search_transaction()
    elif choice==6:
        delete_transaction()
    elif choice==7:
        monthly_report()
    elif choice==8:
        set_budget()
    elif choice==9:
        check_budget()
    elif choice==10:
        print("Thank You for Using Personal Finance System!")
        break
    else:
        print("Invalid Choice!")