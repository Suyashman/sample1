from utils.expense_manager import addexpense,viewexpense,showtotal

while True:

    print("===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Total")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        addexpense()

    elif choice == "2":
        viewexpense()

    elif choice == "3":
        showtotal()

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice\n")