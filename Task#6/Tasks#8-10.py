#8 ორი მოთამაშე იწყებს "გარბენს". უნდა შეამოწმო რომელი დაასრულებს ნაკლებ დროში
# from datetime import datetime, timedelta
# import random
#
#
# start_time = datetime.now()
#
# player1 = start_time + timedelta(seconds=random.randint(5,20))
# player2 = start_time + timedelta(seconds=random.randint(5,20))
#
# player1_time = (player1 - start_time).total_seconds()
# print(player1_time)
# player2_time = (player2 - start_time).total_seconds()
# print(player2_time)
#
# if player1_time > player2_time:
#     print("გაიმარჯვა პირველმა მოთამაშემ")
# elif player1_time < player2_time:
#     print("გაიმარჯვა მეორე მოთამაშემ")
# else:
#     print("ფრე")

#9 იღბლიანი დაბადების დღე
# მოთამაშემ უნდა შეიყვანოს დაბადების თარიღი და თამაში დაითვლის რამდენი დღეა დარჩენილი შემდეგ დაბადების დღემდე
# birthday = datetime(2000, 12, 10)

# from datetime import datetime
#
# user_input = input("შეიყვანეთ დაბადების თარიღი (yyyy-mm-dd): ")
# birthday = datetime.strptime(user_input, "%Y-%m-%d").date()
# today = datetime.now().date()
#
# next_birthday = datetime(year=today.year, month=birthday.month, day=birthday.day).date()
# print(f"შემდეგ წელს შენი დაბადების თარიღია: {next_birthday}")
#
# while next_birthday < today:
#     next_birthday = datetime(year=next_birthday.year, month=birthday.month, day=birthday.day).date()
# left_days = (next_birthday - today).days
# print(f"შემდეგ დაბადების დღემდე დარჩენილია {left_days} დღე")

#10 საცავი - ჯუნიორ ჰაკერი :)
# თამაში არის შემდეგი -
# გვაქვს სეიფი რომელსაც აქვს ციფრები 1-6 მდე პაროლი არ ვიცით,
# ყოველ დღე კომპიუტერი აგენერირებს ახალ პაროლს (შემთხვევითობის პრინციპით)
# პაროლი არის 4 ციფრიანი. ჩვენი მიზანია დავწეროთ ისეთი კოდი რომელიც შეამოწმებს ვარიანტებს
# და როცა მოხდება კომპიუტერის მიერ დაგენერირებული პაროლის დამთხვევა უნდა გამოვიტანოთ შეტყობინება "პაროლი სწორია, საცავი გახსნილია",
# აუცილებელი პირობაა გამოვიტანოთ ყველა ჩვენს მიერ ნაცადი პაროლი სანამ მივალთ სწორ ვარიანტამდე.

# import random
# import itertools
#
# safe_numbers = [1, 2, 3, 4, 5, 6]
# computer_password = tuple(random.choices(safe_numbers, k=4))
# all_combination = itertools.product(safe_numbers, repeat=4)
#
#
# for guess in all_combination:
#     print(guess)
#     if guess == computer_password:
#         print("პაროლი სწორია, საცავი გახსნილია!")
#         break