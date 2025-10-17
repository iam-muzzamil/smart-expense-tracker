# modules/tracker.py

import json
from modules.expenses import Expense

class ExpenseTracker:
    def __init__(self, file_path):
        self.file_path = file_path      # path to data/expenses.json
        self.expenses = []              # list to store Expense objects
        self.load_expenses()            # load saved expenses at startup

    def add_expense(self, category, amount, description):
        """Add a new expense entry"""
        expense = Expense(category, amount, description)
        self.expenses.append(expense)
        print(f"✅ Added: {expense}")
        self.save_expenses()            # Save immediately after adding

    def save_expenses(self):
        """Save all expenses to JSON file"""
        data = [e.to_dict() for e in self.expenses]
        with open(self.file_path, 'w') as f:
            json.dump(data, f, indent=4)

    def load_expenses(self):
        """Load previous expenses from JSON file"""
        try:
            with open(self.file_path, 'r') as f:
                data = json.load(f)
                # Convert each dictionary into an Expense object
                self.expenses = [Expense(**d) for d in data]
        except (FileNotFoundError, json.JSONDecodeError):
            self.expenses = []

    def show_summary(self):
        """Show total spending and category-wise breakdown"""
        if not self.expenses:
            print("No expenses found yet.")
            return

        total = sum(e.amount for e in self.expenses)
        print(f"\n💰 Total Spent: Rs.{total}\n")

        categories = {}
        for e in self.expenses:
            categories[e.category] = categories.get(e.category, 0) + e.amount

        print("📊 Spending by Category:")
        for cat, amt in categories.items():
            print(f" - {cat}: Rs.{amt}")