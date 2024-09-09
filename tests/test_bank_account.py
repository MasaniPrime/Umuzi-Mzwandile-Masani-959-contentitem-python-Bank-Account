import pytest
from decimal import Decimal

from banking.bank_account import BankAccount


@pytest.fixture
def account():
    return BankAccount(12)


@pytest.fixture
def account_with_1000_as_balance(account):
    account.deposit(1000)
    return account


@pytest.fixture
def account_with_float_as_balance(account):
    account.deposit(100.50)
    return account


def test_bank_account_balance_after_instantiating(account):
    assert account.balance == 0


def test_bank_account_deposit(account):
    account.deposit(1500)
    assert account.balance == 1500


def test_bank_account_withdraw(account_with_1000_as_balance):
    account_with_1000_as_balance.withdraw(500)
    assert account_with_1000_as_balance.balance == 500


def test_bank_account_compound_interest(account_with_1000_as_balance):
    account_with_1000_as_balance.compound_interest()
    assert account_with_1000_as_balance.balance == 1010


def test_bank_account_multiple_compound_interest(account_with_1000_as_balance):
    account_with_1000_as_balance.compound_interest()
    account_with_1000_as_balance.compound_interest()
    assert account_with_1000_as_balance.balance == Decimal("1020.10")


def test_bank_account_round_half_up(account_with_float_as_balance):
    account_with_float_as_balance.compound_interest()
    assert account_with_float_as_balance.balance == Decimal("101.51")


def test_bank_account_deposit_negative_amount(account):
    with pytest.raises(ValueError, match="Deposit amount must be positive."):
        account.deposit(-1500)


def test_bank_account_withdraw_negative_amount(account):
    with pytest.raises(ValueError, match="Withdrawal amount must be positive."):
        account.withdraw(-500)


def test_bank_account_withdraw_more_than_balance(account_with_1000_as_balance):
    with pytest.raises(
        ValueError, match="Insufficient funds. Cannot withdraw more than the balance."
    ):
        account_with_1000_as_balance.withdraw(2000)
