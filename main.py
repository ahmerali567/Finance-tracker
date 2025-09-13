# main.py
from helpers import (
    load_transactions, add_transaction, display_transactions,
    calculate_summary, recursive_sum_expenses, save_transactions
)

def menu():
    transactions = load_transactions()

    while True:
        print("\n===== Personal Finance Tracker =====")
        print("1. Add Transaction")
        print("2. View All Transactions")
        print("3. Show Summary")
        print("4. Recursive Sum of Expenses")
        print("5. Save & Exit")
        print("0. Exit without saving")            

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_transaction(transactions)

        elif choice == "2":
            display_transactions(transactions)

        elif choice == "3":
            calculate_summary(transactions)

        elif choice == "4":
            total = recursive_sum_expenses(transactions)
            print(f"\nRecursive sum of expenses: {round(total,2)}")

        elif choice == "5":
            save_transactions(transactions)
            print("Saved. Goodbye!")
            break

        elif choice == "0":
            print("Exiting without saving.")
            break

        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    print("Hello! Starting Personal Finance Tracker (CLI).")
    menu()
