#1 მოცემულია სიტყვა "ABCD". დაბეჭდე ყველა შესაძლო ვარიანტი და **დაითვალე** რამდენია სულ რაოდენობრივად (უნდა დააბრუნო რიცხვი)
from importlib import import_module
from itertools import count, combinations, permutations, repeat

# import itertools
#
# word = "ABCD"
#
# combination = list(itertools.combinations(word, 2))
# print("კომბინაციები" , combination)
# print("კომბინაციების რაოდენობა", len(combination))

#2 იპოვე მომდევნო კვირის პირველი სამშაბათი, საწყისი თარიღი არის დღევანდელი დღე (ხელით არ გაწეროთ თარიღი)
# from datetime import datetime, timedelta
#
# current_date = datetime.now()
# print(current_date)
#
# target_date = current_date + timedelta(days=1)
# print(target_date)
#
# while target_date.weekday() != 1:
#     target_date = target_date + timedelta(days=1)
#
# print("დღეს არის:", current_date.strftime("%Y/%m/%d (%A)"))
# print("შემდეგი კვირის სამშაბათი იქნება: ", target_date.strftime("%Y/%m/%d (%A)"))

#3 დაადგინე, არის თუ არა შეყვანილი წელი ნაკიანი, მომხმარებელს შემოჰყავს მხოლოდ წელი და ვეუბნებით არის თუ არა ნაკიანი
import calendar

# myinput = int(input("შეიყვანე წელი: "))
#
#
# if (myinput % 4 == 0 and myinput % 100 != 0) or (myinput % 400 == 0):
#     print(f"{myinput} წელი ნაკიანია.")
# else:
#     print(f"{myinput} არ არის ნაკიანი წელი.")

#4 დაითვალე რამდენი კვირაა დარჩენილი ახალ წლამდე, საწყისი თარიღი არის დღევანდელი დღე (ხელით არ გაწეროთ თარიღი)

# from datetime import datetime
#
# current_date = datetime.now().date()
# print(current_date)
# next_year = current_date.year + 1
# print(next_year)
#
# new_year = datetime(next_year, 1, 1).date()
# print(new_year)
#
# days_left = (new_year - current_date).days
# print(days_left)
#
# weeks_left = days_left // 7
# extra_days = days_left % 7
# print(f"ახალ წლამდე დარჩილინია {weeks_left} კვირა და {extra_days} დღე")


#5 შექმენი ყველა 3-ელემენტიანი კომბინაცია სიიდან \[1,2,3,4,5] (itertools-ის გამოყენებით)
# import itertools
#
# mylist = [1, 2, 3, 4, 5]
# combination = list(itertools.permutations(mylist, 3))
# print(combination)


#6 მიიღე ყველა კომბინაცია "XYZ"-ის სიმბოლოებით სიგრძე 1-დან 3-მდე
# მაგალითი: X, Y, Z, XY, XZ, YZ, XYZ უნდა მივიღოთ მსგავსი შედეგი.

# import itertools
#
# symbol = "XYZ"
#
# combinations1 = list(itertools.combinations(symbol, 1))
# combinations2 = list(itertools.combinations(symbol, 2))
# combinations3 = list(itertools.combinations(symbol, 3))
# print(combinations1)
# print(combinations2)
# print(combinations3)
#
# x = ["".join(i) for i in combinations1]
# print(x)
# y = ["".join(i) for i in combinations2]
# print(y)
# z = ["".join(i) for i in combinations3]
# print(z)
#
# all_list = x + y + z
# print(all_list)
#
# Task_output = ",".join(all_list)
# print(Task_output)

#7 თამაში უკუსვლაზე
# კომპიუტერი ირჩევს შემთხვევითობის პრინციპით რიცხვს 1-20 მდე, მოთამაშეს აქვს მხოლოდ 5 წამი რიცხვის გამოსაცნობად,
# თუ 5 წამში სწორ რიცხვს ვერ შეიყვანს,
# თამაში სრულდება და გამოდის ტექსტი "დრო ამოიწურა, თქვენ დამარცხდით".


from datetime import datetime, timedelta
# import time, random
#
# compiuter_input = random.randint(1, 20)
# print(compiuter_input)
#
# start_time = time.time()
# print(start_time)
#
# player_input = int(input("შენ უნდა გამოიცნო რიცხვი 1-დან 20 მდე 5 წამში "))
#
# end_time = time.time()
# print(end_time)
#
# spent_time = end_time - start_time
# print(type(spent_time))
#
#
# if spent_time > 5 and player_input == compiuter_input:
#     print("დრო ამოიწურა, თქვენ დამარცხდით")
# elif spent_time < 5 and player_input == compiuter_input:
#     print("გამოიცანი")
# else:
#     print("ვერ გამოიცანი")