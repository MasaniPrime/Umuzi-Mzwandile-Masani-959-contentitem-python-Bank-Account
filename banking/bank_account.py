from decimal import Decimal


class BankAccount:
    def __init__(self, interest_rate, balance=Decimal("0.00")):
        self.balance = balance
        self.interest_rate = Decimal(interest_rate) / Decimal("100")

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.balance += Decimal(amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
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
