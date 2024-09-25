from decimal import Decimal

decimal_precision = Decimal("0.01")

class BankAccount:

    def __init__(self, interest_rate, balance=0):

        self.validate_value(interest_rate, "interest rate")
        self.validate_value(balance, "balance")
        self.balance = Decimal(balance).quantize(decimal_precision)
        self.interest_rate = Decimal(interest_rate) / Decimal("100")

    def validate_value(self, amount, transaction_type):
        if not isinstance(amount, (float, int, Decimal)):
            raise TypeError(f"{transaction_type} must be a number")

        if amount < Decimal("0.00"):
            raise ValueError(f"{transaction_type} must not be negative")

    def deposit(self, amount):
        self.validate_value(amount, "deposit amount")
        self.balance = (self.balance + Decimal(amount)).quantize(decimal_precision)

    def withdraw(self, amount):
        self.validate_value(amount, "withdrawal amount")

        if amount > self.balance:
            raise ValueError(
                "Insufficient funds. Cannot withdraw more than the balance."
            )
        self.balance = (self.balance - Decimal(amount)).quantize(decimal_precision)

    def compound_interest(self):
        monthly_rate = self.interest_rate / Decimal("12")
        interest = self.balance * monthly_rate
        self.balance += interest
        self.balance = self.balance.quantize(decimal_precision, rounding="ROUND_HALF_UP")
