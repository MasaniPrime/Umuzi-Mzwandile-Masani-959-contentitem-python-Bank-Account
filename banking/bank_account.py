from decimal import Decimal


class BankAccount:

    def __init__(self, interest_rate, balance=Decimal("0.00")):
        if not isinstance(interest_rate, (float, int, Decimal)):
            raise TypeError("Amount must be an number")

        self.validate_values(balance, "interest")
        self.balance = balance
        self.interest_rate = Decimal(interest_rate) / Decimal("100")

    def validate_values(self, amount, transaction_type):
        if amount < Decimal("0.00"):
            values = {
                "interest": "Interest rate",
                "deposit": "Deposit amount",
                "withdrawal": "Withdrawal amount",
            }
            raise ValueError(f"{values[transaction_type]} must be positive.")

    def deposit(self, amount):
        self.validate_values(amount, "deposit")
        self.balance += Decimal(amount)

    def withdraw(self, amount):
        self.validate_values(amount, "withdrawal")

        if amount > self.balance:
            raise ValueError(
                "Insufficient funds. Cannot withdraw more than the balance."
            )
        self.balance -= Decimal(amount)

    def compound_interest(self):
        monthly_rate = self.interest_rate / Decimal("12")
        interest = self.balance * monthly_rate
        self.balance += interest
        self.balance = (self.balance).quantize(
            Decimal("0.01"), rounding="ROUND_HALF_UP"
        )
