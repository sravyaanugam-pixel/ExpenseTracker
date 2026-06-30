expenses = []

while True:
    print("\n====== EXPENSE TRACKER ======")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Average Expense")
    print("5. Highest Expense")
    print("6. Lowest Expense")
    print("7. Delete Expense")
    print("8. Exit")

    choice = input("Enter your choice (1-8): ")

    if choice == "1":
        amount = float(input("Enter expense amount: ₹"))
        expenses.append(amount)
        print("Expense added successfully!")

    elif choice == "2":
        if len(expenses) == 0:
            print("No expenses recorded.")
        else:
            print("\nExpenses:")
            for i in range(len(expenses)):
                print(f"{i + 1}. ₹{expenses[i]}")

    elif choice == "3":
        total = sum(expenses)
        print("Total Expense: ₹", total)

    elif choice == "4":
        if len(expenses) == 0:
            print("No expenses to calculate average.")
        else:
            average = sum(expenses) / len(expenses)
            print("Average Expense: ₹", round(average, 2))

    elif choice == "5":
        if len(expenses) == 0:
            print("No expenses recorded.")
        else:
            print("Highest Expense: ₹", max(expenses))

    elif choice == "6":
        if len(expenses) == 0:
            print("No expenses recorded.")
        else:
            print("Lowest Expense: ₹", min(expenses))

    elif choice == "7":
        if len(expenses) == 0:
            print("No expenses to delete.")
        else:
            print("\nExpenses:")
            for i in range(len(expenses)):
                print(f"{i + 1}. ₹{expenses[i]}")

            delete = int(input("Enter expense number to delete: "))
            if 1 <= delete <= len(expenses):
                removed = expenses.pop(delete - 1)
                print(f"Deleted expense ₹{removed}")
            else:
                print("Invalid expense number.")

    elif choice == "8":
        print("\nFinal Total Expense: ₹", sum(expenses))
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 8.")