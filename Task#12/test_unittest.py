# import unittest
#
# #Task#1
# class Calculator:
#     def add(self, a, b):
#         return a + b
#
#     def subtract(self, a, b):
#         return a - b
#
#     def multiply(self, a, b):
#         return a * b
#
#     def divide(self, a, b):
#         if b == 0:
#             raise ValueError("0-ზე გაყოფა არ შეიძლება")
#         return a / b
#
#
# class TestCalculator(unittest.TestCase):
#
#     def setUp(self):
#         self.calc = Calculator()
#
#     def test_add(self):
#         self.assertEqual(self.calc.add(5, 3), 8)
#
#     def test_subtract(self):
#         self.assertEqual(self.calc.subtract(10, 4), 6)
#
#     def test_multiply(self):
#         self.assertEqual(self.calc.multiply(2, 5), 10)
#
#     def test_divide(self):
#         self.assertEqual(self.calc.divide(10, 2), 5)
#
#     def test_divide_by_zero(self):
#         with self.assertRaises(ValueError):
#             self.calc.divide(10, 0)
#
#
# #Task#2
#
# class BankAccount:
#     def __init__(self):
#         self.balance = 0
#
#     def deposit(self, amount):
#         if amount < 0:
#             raise ValueError("უარყოფითი თანხა არ შეიძლება")
#         self.balance += amount
#
#     def withdraw(self, amount):
#         if amount > self.balance:
#             raise ValueError("არასაკმარისი თანხა")
#         self.balance -= amount
#
#
# class TestBankAccount(unittest.TestCase):
#
#     def setUp(self):
#         self.account = BankAccount()
#
#     def test_deposit(self):
#         self.account.deposit(100)
#         self.assertEqual(self.account.balance, 100)
#
#     def test_negative_deposit(self):
#         with self.assertRaises(ValueError):
#             self.account.deposit(-50)
#
#     def test_withdraw_too_much(self):
#         with self.assertRaises(ValueError):
#             self.account.withdraw(100)
#
#
# #Task#3
#
# def get_status(response):
#     if "status" not in response:
#         raise KeyError("status არ არსებობს")
#     return response["status"]
#
#
# class TestJsonResponse(unittest.TestCase):
#
#     def test_status_exists(self):
#         self.assertEqual(
#             get_status({"status": "success"}),
#             "success"
#         )
#
#     def test_status_missing(self):
#         with self.assertRaises(KeyError):
#             get_status({"name": "Ana"})
#
#
# if __name__== "_main_":
#     unittest.main()