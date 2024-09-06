import decimal


class BankAccount:

    def set_interest_and_amount(self, interest_rate: float) -> None:

        self.amount = 0
        self.interest_rate = decimal.Decimal(interest_rate / 100)

    # def account_amount(self, amount):
    #     self.amount = 
    #     return self.amount

    def new_amount(self, amount):
        self.amount = 0
        return self.amount  # return the updated balance after depositing or withdrawing

    def deposit(self, deposit_amount: float) -> None:
        return self.amount + deposit_amount

    def withdraw(self, withdrawal_amount: float) -> None:
        return self.amount - withdrawal_amount

    def compound_interest(self) -> None:
        return self.amount * (1 + self.interest_rate)

    def balance(self):
        self.amount
    


# class Balance:

#     def __init__(self):
#         self.amount = 0


#     def deposit(self, monies):
#         return self.amount + monies
    




account = BankAccount(interest_rate=12)
print(account.balance)
# print(account.deposit(300))
# print(account.balance())


"""
account = BankAccount(
    interest_rate=12
)  # when a bank account is constructed, you must set the interest rate
print(account.balance)  # this will print 0.00
account.deposit(amount=1500)
print(account.balance)  # this will print 1500.00
account.withdraw(amount=500)
print(account.balance)  # this will print 1000.00
account.compound_interest()
print(account.balance)  # this will print 1010.00

"""

dir(int)