# #1 დაწერეთ პაროლის გენერატორი.
# დავალების შესრულებაში დაგეხმარებათ: random მოდული, while ან for ციკლი, list,
# სტრიქონის ფორმატირება.
# input ის მეშვეობით უნდა შეგვეძლოს მითითება რა სიგრძის პაროლი გვინდა და რა
# სიმბოლეობიდან გენერირდება იგი: პაროლის სიგრძეს ირჩევს მომხმარებელი, უნდა თუ
# არა სიმბოლოები, რიცხვები, დიდი/პატარა ასოები (ლათინურად) თუ ქართულს შემოიტანს
# უნდა დაუწერო რომ “შეიყვანე მხოლოდ ლათინური ასოები”
import string
from collections import deque


# import random
# import string
#
# upper = string.ascii_uppercase
# lower = string.ascii_lowercase
# digits = string.digits
# symbols = string.punctuation
#
# user_input1 = int(input("გთხოვთ აირჩიეთ პაროლის სიგრძე? "))
#
#
# choice_letter = ""
# x = True
#
# while x:
#     user_input2 = input("შეიყვან რიცხვით მნიშვნელობას? y/n ")
#     user_input3 = input("შეიყვან დიდ ლათინურ ასოებს? y/n ")
#     user_input4 = input("შეიყვან პატარა ლათინურ ასოებს? y/n ")
#     user_input5 = input("შეიყვან სიმბოლოებს? y/n ")
#
#     if user_input2.isalpha() and user_input3.isalpha() and user_input4.isalpha() and user_input5.isalpha():
#         x = False
#     else:
#         print("შეიყვანე ლათინური ასოები!")
#
# for i in range(user_input1):
#
#     if user_input2 == "y" and len(choice_letter) < user_input1:
#         choice_letter += random.choice(digits)
#     if user_input3 == "y" and len(choice_letter) < user_input1:
#         choice_letter += random.choice(upper)
#     if user_input4 == "y" and len(choice_letter) < user_input1:
#         choice_letter += random.choice(lower)
#     if user_input5 == "y" and len(choice_letter) < user_input1:
#         choice_letter += random.choice(symbols)
# print(choice_letter)


#2 პაროლის შეფასება
# ამოცანა: მომხმარებლის შეყვანილი პაროლი შეაფასე 0–10 შკალით: სიგრძე, ციფრები, სიმბოლოები,
# დიდი/პატარა ასოები, განმეორებადი სიმბოლოების არსებობა.
# მოთხოვნები: გამოიტანე “weak/medium/strong”

# import string
#
# total = 0
# password = input("Enter your password: ")
#
# lowercase = list(string.ascii_lowercase)
# uppercase = list(string.ascii_uppercase)
# digits = list(string.digits)
# symbols = list(string.punctuation)
#
# length_bonus_available = True
#
# for char in password:
#     if char in lowercase:
#         total += 2
#         lowercase = []
#     if char in uppercase:
#         total += 2
#         uppercase = []
#     if char in digits:
#         total += 2
#         digits = []
#     if char in symbols:
#         total += 2
#         symbols = []
#     if len(password) > 9 and length_bonus_available:
#         total += 2
#         length_bonus_available = False
#
# print(f"Your password is: {total}")

#3
# def fibonacci(i):
#     fib = [0, 1]
#     while len(fib) < i:
#         fib.append(fib[-1] + fib[-2])
#     return fib
#
# user_input = input("შეიყვანე რიცხვი: ")
#
# if user_input.isdigit():
#     print(fibonacci(int(user_input)))
# else:
#     print("გთხივთ შეიყვანოთ მხოლოდ რიცხვი! ")




