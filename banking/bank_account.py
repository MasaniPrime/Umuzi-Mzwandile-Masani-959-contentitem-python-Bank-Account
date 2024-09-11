from decimal import Decimal


class BankAccount:

    def __init__(self, interest_rate, balance=Decimal("0.00")):

        # args = (interest_rate, balance)

        def validate_values(self, amount, transaction_type):
            
            if not all(isinstance(amount, (float, int, Decimal)) for arg in amount):
                raise TypeError(f"All amounts must be a number")
            
            if amount <= Decimal("0.00"):
                raise ValueError(f"{transaction_type} must not be negative.")

        if not (
            isinstance(interest_rate, (float, int, Decimal))
            and isinstance(balance, (float, int, Decimal))
        ):
            raise TypeError("Amount must be an number")

        self.validate_values("interest rate", interest_rate)
        self.validate_values("balance", balance)

        self.balance = Decimal(balance)
        self.interest_rate = Decimal(interest_rate) / Decimal("100")

    def deposit(self, amount):
        self.validate_values(amount, "deposit amount")
        self.balance += Decimal(amount)

    def withdraw(self, amount):
        self.validate_values(amount, "withdrawal amount")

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
