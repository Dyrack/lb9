import pytest
from bank_account import BankAccount


@pytest.fixture()
def account():
    return BankAccount("Ivan", 1000)


@pytest.mark.parametrize("amount,expected", [
    (100, 1100),
    (50, 1050),
])
def test_deposit(account, amount, expected):
    account.deposit(amount)
    assert account.balance == expected


@pytest.mark.parametrize("amount,expected", [
    (100, 900),
    (200, 800),
])
def test_withdraw(account, amount, expected):
    account.withdraw(amount)
    assert account.balance == expected


def test_withdraw_insufficient_funds(account):
    with pytest.raises(ValueError):
        account.withdraw(2000)


def test_transfer():
    acc1 = BankAccount("A", 500)
    acc2 = BankAccount("B", 300)

    acc1.transfer(acc2, 200)

    assert acc1.balance == 300
    assert acc2.balance == 500


@pytest.mark.parametrize("percent,expected", [
    (10, 100),
    (5, 50),
])
def test_calculate_commission(account, percent, expected):
    assert account.calculate_commission(percent) == expected


def test_negative_commission(account):
    with pytest.raises(ValueError):
        account.calculate_commission(-5)
