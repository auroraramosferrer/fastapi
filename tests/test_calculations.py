from operator import mul
import pytest

from app.calculations import add, subtract, multiply, divide, double, BankAccount, InsufficientFunds

@pytest.fixture
def zero_bank_account():
    return BankAccount()

@pytest.fixture
def bank_account():
    return BankAccount(50)

@pytest.mark.parametrize("num1, num2, expected", [
    (3, 2, 5),
    (4, 6, 10),
    (12, 4, 16)
])


def test_add(num1, num2, expected):
    assert add(num1, num2) == expected

def test_subtract():
    assert subtract(2, 1) == 1

def test_multiply():
    assert multiply(1, 2) == 2

def test_divide():
    assert divide(2, 1) == 2

def test_double():
    assert double(12) == 24


def test_bank_set_inital_amount(bank_account):
    assert bank_account.balance == 50

def test_bank_default_amout(zero_bank_account):
    assert zero_bank_account.balance == 0

def test_bank_withdraw(bank_account):
    bank_account.withdraw(30)
    assert bank_account.balance == 20

def test_bank_deposit(bank_account):
    bank_account.deposit(30)
    assert bank_account.balance == 80

def test_bank_interest(bank_account):
    bank_account.collect_interest()
    assert bank_account.balance == 50*1.1

@pytest.mark.parametrize("deposited, withdrew, expected", [
    (200, 100, 100),
    (500, 230, 270),
    (1200, 250, 950)
])

def test_bank_transaction(zero_bank_account, deposited, withdrew, expected):
    zero_bank_account.deposit(deposited)
    zero_bank_account.withdraw(withdrew)
    assert zero_bank_account.balance == expected

def test_insufficient_funds(bank_account):
    with pytest.raises(InsufficientFunds):
        bank_account.withdraw(200)
