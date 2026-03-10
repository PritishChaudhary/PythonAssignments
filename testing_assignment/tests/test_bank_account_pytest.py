import pytest
from src.bank_account import BankAccount, InsufficientFunds

@pytest.fixture
def account():
    return BankAccount()

@pytest.fixture
def account_with_balance():
    return BankAccount(balance=1000)

#Positive test cases:
def test_default_balance_is_zero(account):
    assert account.balance() == 0

def test_initial_balance(account_with_balance):
    assert account_with_balance.balance() == 1000

def test_deposit_valid_amount(account):
    account.deposit(100)
    assert account.balance() == 100

def test_multiple_deposits(account):
    account.deposit(300)
    account.deposit(200)
    assert account.balance() == 500

def test_deposit_on_existing_balance(account_with_balance):
    account_with_balance.deposit(500)
    assert account_with_balance.balance() == 1500

def test_withdraw_valid_amount(account_with_balance):
    account_with_balance.withdraw(200)
    assert account_with_balance.balance() == 800

def test_withdraw_exact_balance(account_with_balance):
    account_with_balance.withdraw(1000)
    assert account_with_balance.balance() == 0

def test_deposit_then_withdraw(account):
    account.deposit(800)
    account.withdraw(450)
    assert account.balance() == 350

def test_withdraw_then_deposit(account_with_balance):
    account_with_balance.withdraw(400)
    account_with_balance.deposit(200)
    assert account_with_balance.balance() == 800

#Negative test cases:
def test_deposit_zero(account):
    with pytest.raises(ValueError):
        account.deposit(0)

def test_deposit_negative(account):
    with pytest.raises(ValueError):
        account.deposit(-100)

def test_withdraw_zero(account_with_balance):
    with pytest.raises(ValueError):
        account_with_balance.withdraw(0)

def test_withdraw_negative(account_with_balance):
    with pytest.raises(ValueError):
        account_with_balance.withdraw(-100)

def test_withdraw_from_empty_account(account):
    with pytest.raises(InsufficientFunds):
        account.withdraw(1)

def test_withdraw_more_than_balance(account_with_balance):
    with pytest.raises(InsufficientFunds):
        account_with_balance.withdraw(2000)

#Edgecase test cases:
def test_failed_withdraw_balance_unchanged(account_with_balance):
    try:
        account_with_balance.withdraw(9999)
    except InsufficientFunds:
        pass
    assert account_with_balance.balance() == 1000

def test_deposit_float_amount(account):
    account.deposit(99.99)
    assert account.balance() == pytest.approx(99.99)



