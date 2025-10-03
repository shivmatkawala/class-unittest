import unittest
from arith import Arith_Ops

class TestArith_Ops(unittest.TestCase):
    def setUp(self):
        self.ari = Arith_Ops(5, 2)
        
    def test_addition(self):
        result = self.ari.addition()
        self.assertEqual(result, 7)
        
    def test_substraction(self):
        result = self.ari.substract()
        self.assertEqual(result, 3)
        
if __name__ == "__main___":
    unittest.main()
    