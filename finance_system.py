# class attributes and methods to manage a global interest rate for all accounts
class FinanceSystem:
    global_interest_rate = 0.05  # Class variable

    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    @classmethod
    def get_global_interest_rate(cls):
        return cls.global_interest_rate

    @classmethod
    def set_global_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Interest rate cannot be negative")
        cls.global_interest_rate = rate


# Print initial global interest rate
print(FinanceSystem.get_global_interest_rate())

# Create two account instances
account1 = FinanceSystem("Alice", 1000)
account2 = FinanceSystem("Bob", 2000)

# Print global interest rate after creating accounts
print(FinanceSystem.get_global_interest_rate())

# Update global interest rate (THIS WILL RAISE ERROR)
FinanceSystem.set_global_interest_rate(-0.03)

# Print global interest rate after updating it
print(FinanceSystem.get_global_interest_rate())
