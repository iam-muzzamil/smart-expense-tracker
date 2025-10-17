from modules.tracker import ExpenseTracker

tracker = ExpenseTracker("data/expenses.json")

tracker.add_expense("Food", 250, "Dinner at cafe")
tracker.add_expense("Travel", 500, "Cab to office")
tracker.show_summary()