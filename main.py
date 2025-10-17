# main.py

from modules.tracker import ExpenseTracker

def main():
    tracker = ExpenseTracker("data/expenses.json")

    while True:
        print("\n=== 💸 SMART EXPENSE TRACKER ===")
        print("1. Add Expense")
        print("2. View Summary")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            category = input("Enter category (Food/Travel/Bills/etc): ")
            try:
                amount = float(input("Enter amount (Rs): "))
            except ValueError:
                print("❌ Invalid amount! Please enter a number.")
                continue
            description = input("Enter description: ")
            tracker.add_expense(category, amount, description)

        elif choice == "2":
            tracker.show_summary()

        elif choice == "3":
            print("👋 Exiting Smart Expense Tracker. All data saved successfully.")
            break

        else:
            print("❌ Invalid choice, please try again.")

if __name__ == "__main__":
    main()