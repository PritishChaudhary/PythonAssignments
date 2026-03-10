import unittest
from src.bank_account import BankAccount, InsufficientFunds

class TestBankAccount(unittest.TestCase):
    def setUp(self):
        self.account = BankAccount()                    #empty account
        self.account_with_balance = BankAccount(1000)   #account with 1000

    def test_default_balance_zero(self):
        self.assertEqual(self.account.balance(), 0)

    def test_custom_initial_balance(self):
        self.assertEqual(self.account_with_balance.balance(), 1000)

    def test_deposit_valid_amount(self):
        self.account.deposit(200)
        self.assertEqual(self.account.balance(), 200)

    def test_multiple_deposits(self):
        self.account.deposit(100)
        self.account.deposit(300)
        self.assertEqual(self.account.balance(), 400)

    def test_deposit_then_withdraw(self):
        self.account.deposit(500)
        self.account.withdraw(200)
        self.assertEqual(self.account.balance(), 300)

    def test_deposit_on_existing_balance(self):
        self.account_with_balance.deposit(500)
        self.assertEqual(self.account_with_balance.balance(), 1500)

    def test_withdraw_valid_amount(self):
        self.account_with_balance.withdraw(400)
        self.assertEqual(self.account_with_balance.balance(), 600)

    def test_withdraw_exact_balance(self):
        self.account_with_balance.withdraw(1000)
        self.assertEqual(self.account_with_balance.balance(), 0)

    #Negative unit test
    def test_deposit_zero(self):
        with self.assertRaises(ValueError):
            self.account.deposit(0)

    def test_deposit_negative(self):
        with self.assertRaises(ValueError):
            self.account.deposit(-50)

    def test_withdraw_zero(self):
        with self.assertRaises(ValueError):
            self.account_with_balance.withdraw(0)

    def test_withdraw_negative_raises(self):
        with self.assertRaises(ValueError):
            self.account_with_balance.withdraw(-50)

    #withdraw more than balance should raise InsufficientFunds
    def test_withdraw_exceeds_balance(self):
        with self.assertRaises(InsufficientFunds):
            self.account_with_balance.withdraw(9999)

    #withdraw from empty account should raise InsufficientFunds
    def test_withdraw_from_empty_raises(self):
        with self.assertRaises(InsufficientFunds):
            self.account.withdraw(1)

    #Edgecases
    def test_failed_withdraw_balance_unchanged(self):
        acc = BankAccount(balance=1000)
        try:
            acc.withdraw(9999)
        except InsufficientFunds:
            pass
        self.assertEqual(acc.balance(), 1000)

    def test_float_deposit(self):
        acc = BankAccount()
        acc.deposit(49.99)
        self.assertAlmostEqual(acc.balance(), 49.99)

if __name__ == "__main__":
    unittest.main()