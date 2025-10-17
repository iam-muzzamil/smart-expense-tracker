class Expense:
    def __init__(self, category, amount, description):
        self.category = category
        self.amount = amount
        self.description = description

    def to_dict(self):
        # """Convert Expense object to dictionary (for saving in JSON)"""
        return{
            "category": self.category,
            "amount": self.amount,
            "description": self.description
        }
    
    def __str__(self):
        # Readable expense when you pass the string
        return f"[{self.category}] Rs.{self.amount} {self.description}"
    
    