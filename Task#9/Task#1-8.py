#Task1
# შექმენი კლასი BankAccount, რომელსაც ექნება:
# დახურული ატრიბუტები: __balance, __owner.
# მეთოდი deposit(amount) – თანხის დამატება.
# მეთოდი withdraw(amount) – თანხის გამოტანა (არ უნდა გადავიდეს მინუსში).
# მეთოდი get_balance() – მხოლოდ წაკითხვისთვის.
# დაწერე კოდი ისე, რომ მომხმარებელს პირდაპირ __balance-ზე წვდომა არ ჰქონდეს.
import unittest
from operator import itemgetter
from unittest.mock import PropertyMock


# class BankAccount:
#     def __init__(self, owner, initial_balance):
#         self.__owner = owner
#         self.__balance = initial_balance
#     def deposit(self, amount):
#         if amount > 0:
#             self.__balance += amount
#             print(f"ჩაირიცხა {amount}. ახალი ბალანსი {self.__balance}")
#         else:
#             print("არასწორი თანხა")
#
#     def withdraw(self, amount):
#         if amount <= 0:
#             print("შეყვანილია არასწორი თანხა")
#         elif amount > self.__balance:
#             print("არ არის საკმარისი თანხა")
#         else:
#             self.__balance -= amount
#             print(f"გამოტანილია {amount}. დარჩენილი ბალანსი {self.__balance}")
#
#     def get_balance(self):
#         return self.__balance
#
# account = BankAccount("ana", 0)
# account.deposit(0)
# account.withdraw(165)
# print(f"მიმდინარე ბალანსი {account.get_balance()}")


#Task2
# შექმენი კლასი ShoppingCart, რომელსაც ექნება:
# ატრიბუტი items (სიაში პროდუქტების რაოდენობა).
# __len__() დააბრუნებს პროდუქტების რაოდენობას.
# __eq__() ორი კალათის შედარება – აბრუნებს True, თუ რაოდენობა ტოლია.
# გააკეთე 2 კალათა და შეადარე.
# გააკეთე 3 კალათა და შეადარე.
# გააკეთე 4 კალათა და შეადარე.

# class ShoppingCart:
#     def __init__(self, items):
#         self.items = items
#
#     def __len__(self):
#         return len(self.items)
#
#     def __eq__(self, other):
#         return len(self.items) == len(other.items)
#
# #2 cart
# cart1 = ShoppingCart(["apple", "cherry"])
# cart2 = ShoppingCart(["milk", "bread"])
# print(f"2 კალათის შედარება: {cart1 == cart2}")
#
# #3 cart
# cart3 = ShoppingCart(["eggs"])
# print(f"\n3 კალათის შედარება: {cart1 == cart3}, {cart1 == cart2}, {cart2 == cart3}")
#
# #4 cart
# cart4 = ShoppingCart(["juice", "water"])
# print(f"\n4 კალათის შედარება: {cart1 == cart3}, {cart1 == cart2}, {cart1 == cart4}, {cart3 == cart4}")


#Task3
# გამოიყენე @dataclass მოდული კლასის Book შესაქმნელად:
# ველები: title, author, year.
# დაამატე მეთოდი is_classic() → აბრუნებს True, თუ წელი < 1970.
# შექმენი რამდენიმე წიგნი და შეამოწმე ფუნქცია.

# from dataclasses import dataclass
# @dataclass
# class Book:
#         title: str
#         author: str
#         year: int
#
#         def is_classic(self):
#             return self.year < 1970
#
# book1 = Book("Vepkhistqaosani", "Shota Rustaveli", 1200)
# book2 = Book("Data Tutashkhia", "Chabua Amirejibi", 1973)
# book3 = Book("Jakos Khiznebi", "Mikheil Javakhishvili", 1924)
#
# print(book1.title, book1.is_classic())
# print(book2.title, book2.is_classic())
# print(book3.title, book3.is_classic())

#Task4
# შექმენი კლასი Person, რომელსაც ექნება __del__() მეთოდი, რომელიც ბეჭდავს "Person removed" როცა ობიექტი წაიშლება.
# შექმენი ობიექტი, შემდეგ წაშალე del-ით და ნახე როგორ რეაგირებს garbage collector.

# class Person:
#     def __del__(self):
#         print("Person remived")
#
# person1 = Person()
#
# del person1


#Task5
# შექმენი კლასი Temperature, რომელსაც ექნება:
# დახურული ატრიბუტი __celsius.
# get და set property °C-სთვის.
# fahrenheit property (read-only), რომელიც აბრუნებს °F.
# შექმენი ობიექტი, შეცვალე °C და შეამოწმე °F ავტომატურად იცვლება თუ არა.

# class Temperature:
#     def __init__(self, celsius):
#         self.__celsius = celsius
#
#     @property
#     def celsius(self):
#         return self.__celsius
#
#     @celsius.setter
#     def celsius(self, value):
#         self.__celsius = value
#
#     @property
#     def fahrenheit(self):
#         return (self.__celsius * 9 / 5) + 32
#
# temp = Temperature(30)
#
# print("Celsius:",  temp.celsius)
# print("Fahrenheit:", temp.fahrenheit)
#
# # შეცვლის შემდეგ
# temp.celsius = 25
# print("Celsius:", temp.celsius)
# print("Fahrenheit:", temp.fahrenheit)


#Task6
# შექმენი კლასი CustomList, რომელიც:
# ინახავს ელემენტებს.
# __getitem__() – აბრუნებს ელემენტს ინდექსით.
# __setitem__() – ცვლის ელემენტს.
# __iter__() – Iterable უნდა იყოს.
# გამოიყენე for ციკლში შენი CustomList.

# class CustomList:
#     def __init__(self, items):
#         self.items = items
#
#     def __getitem__(self, index):
#         return self.items[index]
#
#     def __setitem__(self, index, value):
#         self.items[index] = value
#
#     def __iter__(self):
#         return iter(self.items)
#
# my_list = CustomList([10, 20, 30])
#
# print(my_list[1])
#
# my_list[1] = 100
# print(my_list[1])
#
# for item in my_list:
#     print(item)


#Task7
# შექმენი კლასი Refrigerator, რომელსაც ექნება:
# ატრიბუტი items (სია).
# __contains__() – აბრუნებს True, თუ პროდუქტი მაცივარშია ("milk" in fridge).
# __str__() – "Fridge with N items".
# __del__() – "Fridge unplugged!".
# დაამატე პროდუქტები, შეამოწმე "milk" in fridge, დაბეჭდე ობიექტი და ბოლოს წაშალე

# class Refrigerator:
#     def __init__(self):
#         self.item = []
#
#     def __contains__(self, item):
#         return item in self.item
#
#     def __str__(self):
#         return (f"Fridge with {len(self.item)} items")
#
#     def __del__(self):
#         return (f"Fridge unplugged!")

#     def add_item(self, item):
#         self.item.append(item)
#
# fridge = Refrigerator()
#
# fridge.add_item("milk")
# fridge.add_item("eggs")
# fridge.add_item("juice")
#
# print("milk" in fridge)
# print("bread" in fridge)
#
# print(fridge)
#
# del fridge

#Task8
# შექმენი კლასი FunnyCalculator, რომელსაც ექნება:
# __add__() – აბრუნებს "Why are you adding numbers? Just buy a calculator".
# __mul__() – აბრუნებს "Multiplication is too mainstream...".
# __truediv__() – თუ გაყოფ 0-ზე, ბეჭდავს "ZeroDivisionError? Nah, let’s just say infinity"
# __str__() – "I’m the funniest calculator in Python!".
# ცადე calc + 5, calc * 2, 10 / calc და ნახე რა მოხდება.

# class FunnyCalculator:
#     def __add__(self, other):
#         return "Why are you adding numbers? Just buy a calculator"
#
#     def __mul__(self, other):
#         return "Multiplication is too mainstream..."
#
#     def __truediv__(self, other):
#         if other == 0:
#             return "ZeroDivisionError? Nah, let’s just say infinity"
#         return "Division? What do you need if for? Just have fun"
#
#     def __rtruediv__(self, other):
#         return "You tried dividing by me? I'm funny for math"
#
#     def __str__(self):
#         return "I’m the funniest calculator in Python!"
#
# calc = FunnyCalculator()
#
# print(calc + 5)
# print(calc * 2)
# print(calc / 0)
# print(10 / calc)
#
# print(calc)