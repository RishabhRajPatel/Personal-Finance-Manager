class Expense:
    def __init__(self,amount, category, date, description):
        self.amount =float(amount)
        self.category = category
        self.date = date
        self.description = description

    def to_list(self):
        """Convert object -> list(for csv saving)"""
        return [self.date, self.category, self.amount, self.description]

    def __str__(self):

        return f"{self.date} | {self.category} | ₹{self.amount} | {self.description}"
        
