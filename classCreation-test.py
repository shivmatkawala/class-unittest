# TESTING A CLASS

import unittest
from classCreation import Bank_Account
class TestBankAccount(unittest.TestCase):
    def setUp(self):
        self.account = Bank_Account(100)
        
    def test_deposit(self):
        self.account.deposit(40)
        self.assertEqual(str(self.account), "Balance: 140" )

    def test_withdraw(self):
        self.account.withdraw(70)
        self.assertEqual(str(self.account), "Balance: 30")
        
        
    def test_insufficient_funds(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(400)


if __name__ == "__main__":
    unittest.main()
    
    