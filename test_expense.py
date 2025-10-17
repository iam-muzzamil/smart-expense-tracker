from modules.expenses import Expense

# Create a few sample expenses
expense1 = Expense("Food", 280, "Lunch with Friends")
expense2 = Expense("Travel", 800, "Uber to Office")

# Test printing (checks __str__)
print(expense1)
print(expense2)

print(expense1.to_dict())
print(expense2.to_dict())