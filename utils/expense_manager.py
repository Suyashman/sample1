from utils.file_handler import load_expenses, save_expenses


def addexpense():
    expenses = load_expenses()

    item = input("Enter the item name : ")
    cost = int(input("Enter the cost of the item : "))

    new_expense = {
        "item" : item,
        "cost" : cost
    }

    expenses.append(new_expense)
    save_expenses(expenses)
    print("Expense Saved successfully ")

def viewexpense():
    expenses = load_expenses()
    if(len(expenses) == 0):
        print("Nothing to show ")
        return

    print(expenses)


def showtotal():
    expenses = load_expenses()
    total_cost = sum(expense["cost"] for expense in expenses)
    print(total_cost)