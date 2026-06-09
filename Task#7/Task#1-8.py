# Task1 შექმენი გენერატორი, რომელიც ტექსტის თითოეულ სიმბოლოს აბრუნებს

# def char_generator(word):
#     for char in word:
#         yield char
#
# my_generator = char_generator("CODE")
# print(next(my_generator))
# print(next(my_generator))
# print(next(my_generator))
# print(next(my_generator))

# Task2 დაწერე პროგრამა რომელშიც მომხმარებელი შემოიყვანს მხოლოდ ციფრებს, ლოგიკა
# უნდა იყოს შემდეგი: გვაქვს კონკრეტული ლისტი და მომხმარებელი უნდა მიწვდეს
# შემოყვანილი ციფრით რომელიმე ელემენტს, თუ ვერ მიწვდება პროგრამა შეცდომაზე არ
# უნდა გავიდეს.

# arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
#
# user_input = input("შეიყვანე ინდექსი: ")
#
# # ვამოწმებ ციფრია თუ არა
# if user_input.isdigit():
#     index = int(user_input)
#
#     try:
#         print("ელემენტი არის:" , arr[index])
#     except IndexError:
#         print("ასეთი ელემენტი არ არსებობს")
#     finally:
#         print("დასრულდა")



#3 შექმენი დეკორატორი, რომელიც ითვლის რამდენჯერ გამოიძახეს ფუნქცია.

# def call(func):
#     count = 0
#     def wrapper():
#         nonlocal count
#         count += 1
#         print("გამოძახება:", count)
#         func()
#
#     return wrapper
#
# @call
# def say():
#     print("Hi")
#
# say()
# say()
# say()

# Task4 მომხმარებელს უნდა დავუსვათ 5 მათემატიკური შეკითხვა, თითოეულზე სწორი
# პასუხი არის 10 ქულა ხოლო არასწორი 0 ქულა, მიღებული პასუხებიდან უნდა
# განვსაზღვროთ რამდენი ქულა აიღო მომხმარებელმა, შევქმნათ ლოფ ფაილი
# game.log და შევინახოთ ყველა ქულა. ბოლოს გამოვუტანოთ მიღებული შედეგი

# import logging
# logging.basicConfig(filename="game.log", level=logging.INFO)
#
# point = 0
#
# user1 = "1 + 1"
# user2 = "4 - 2"
# user3 = "6 / 1"
# user4 = "1 * 1"
# user5 = "4 - 2"
#
#
# try:
#     # პირველი კითხვა
#     user_answer = int(input(f"{user1}: "))
#     if user_answer == 2:
#         print("სწორია")
#         point += 10
#     else:
#         print("არასწორია")
#     # მეორე კითხვა
#     user_answer = int(input(f"{user2}: "))
#     if user_answer == 2:
#         print("სწორია")
#         point += 10
#     else:
#         print("არასწორია")
#     # მესამე კითხვა
#     user_answer = int(input(f"{user3}: "))
#     if user_answer == 6:
#         print("სწორია")
#         point += 10
#     else:
#         print("არასწორია")
#     # მეოთხე კითხვა
#     user_answer = int(input(f"{user4}: "))
#     if user_answer == 1:
#         print("სწორია")
#         point += 10
#     else:
#         print("არასწორია")
#     # მეხუთე კითხვა
#     user_answer = int(input(f"{user5}: "))
#     if user_answer == 2:
#         print("სწორია")
#         point += 10
#     else:
#         print("არასწორია")
#
# except ValueError:
#     print("შეყვანილია არასწორი სიმბოლო, უნდა შეიყვანოთ მხოლოდ რიცხვი!")
#
#
# logging.info("დაგროვილი ქულა\n" + str(point))
# print("დაგროვილი ქულა", point)

#Task5 შექმენით ფაილი quiz.log, შექმენით გენერატორი რომელშიც შენახული იქნება
# 5 შეკითხვა და სათითაოდ დააბრუნებს, მომხმარებელმა უნდა უპასუხოს ყველა
# შეკითხვას და პასუხები შეინახეთ ლოგ ფაილში.

# import logging
# logging.basicConfig(filename="quiz.log", level=logging.INFO)
#
#
# def question_generator():
#     questions = [
#         "1 + 1",
#         "4 / 2",
#         "9 * 2",
#         "10 - 2",
#         "2 + 2 "
#     ]
#     for x in questions:
#         yield x
#
# quiz = question_generator()
# total_questions = 5
# answers = []
#
# for y in range(total_questions):
#     try:
#         current_question = next(quiz)
#         print(f"\nკითხვა {y + 1}: {current_question}")
#
#         user_answer = input("მომხმარებლის პასუხი: ")
#         answers.append(user_answer)
#
#     except StopIteration:
#         break
#
# z = 0
# for i in question_generator():
#     logging.info(f"შენი Quiz-ის შედეგები შეგძლია ნახო აქ - {i} = {answers[z]}")
#     z += 1

#Task6 შექმენი პროგრამა სადაც მომხმარებელი ეჯიბრება კომპიუტერს: ქვა/ბადე/
# მაკრატელის თამაშში, თამაში არის სამამდე, კომპიუტერი შემთხვევითობის
# პრინციპით ირჩევს ამ სამიდან 1-ს , ასევე ტერმინალში მომხმარებელი წერს ერთ-
# ერთს, ერთნაირის შემთხვევაში ფრეა და გრძელდება თამაში 3-მდე, ვინც პირველი
# მიაღწევს 3-ს გამოიტანე შეტყობინება .....-მ გაიმარჯვა, ყველა ნათამაშები ხელი
# უნდა შეინახოო ლოგირების ფაილში.

# import logging
# import random
#
# logging.basicConfig(filename = "mygame.log", level = logging.INFO)
#
# choices = ["ქვა", "მაკრატელი", "ბადე"]
#
# user_point = 0
# computer_point = 0
#
# while user_point < 3 and  computer_point < 3:
#     user = input("შეიყვანე (ქვა / ბადე / მაკრატელი): ")
#     computer = random.choice(choices)
#
#     print("კომპიუტერმა აირჩია: ", computer)
#
#     # ნაბიჯების დალოგვა
#     logging.info(f"User: {user}, Computer: {computer}")
#
#     if user == computer:
#         print("ფრეა")
#         logging.info("Result: Draw")
#
#     elif (
#         (user == "ქვა" and computer ==  "მაკრატელი") or
#         (user == "ბადე" and computer == "ქვა") or
#         (user == "მაკრატელი" and computer == "ბადე")
#     ):
#         print("შენ გაიმარჯვე")
#         user_point += 1
#         logging.info("Result: User win")
#
#     elif user in choices:
#         print("კომპიუტერმა მოიგო")
#         computer_point += 1
#         logging.info("Result: Computer win")
#     else:
#         print("შეყვანილი მონაცემები არასწორია")
#         logging.info("Invalid input")
#
#     print(f"point: {user_point}, computer: {computer_point}\n")
#
# # ბოლო შედეგი
# if user_point == 3:
#     print("შენ გაიმარჯვე თამაშში!")
#     logging.info("Final result: ")
# else:
#     print("კომპიუტერმა გაიმარჯვა!")
#     logging.info("Final result: ")


#Task7 პროგრამა კამათელზე - გვყავს ორი მომხმარებელი Gamer 1 & Gamer 2,
# თითოეულს უნდა გავაგორებინოთ კამათელი თითო თითოჯერ, თუ ფრეა ვიმეორებთ,
# სხვა შემთხვევაში მოგებულ მოთამაშეს უნდა ვკითხოთ კიდევ 1 შანსს მისცემს თუ
# არა წაგებულს და კიდევ გააგორებს თუ არა, თუ უარია ვამთავრებთ, თუ თანახმაა
# იგივე ლოგიკა უნდა გაგრძელდეს სანამ უარს არ იტყვის ერთ-ერთი.

# import random
#
# while True:
#     print("თამაში იწყება")
#
#     while True:
#         x = random.randint(1, 6)
#         y = random.randint(1, 6)
#
#         print(f"X მოთამაშემ გააგორა კამათელი: {x}")
#         print(f"Y მოთამაშემ გააგორა კამათელი: {y}")
#
#         if x == y:
#             print("ფრეა, გრძელდება თამაში")
#         elif x < y:
#             print("გაიმარჯვა X მოთამაშემ")
#             winner = "X"
#             break
#         else:
#             print("გაიმარჯვა Y მოთამაშემ")
#             winner = "Y"
#             break
#
#     answer = input(f"{winner} გააგრძელებ თამაშს? Yes/No: ")
#     if answer != "Yes":
#         print("თამაში დასრულდა")
#         break


#Task8 შექმენი პროგრამა სადაც გექნება გადაცემული 10 სიტყვა ლისტში და ლოგიკა
# არის შემდეგი, ამ სიტყვებიდან 2 ცალს ირჩევ შემთხვევითობის პრინციპით და
# თითოეული სიტყვიდან უნდა ამოაკლო 2 ასო და მომხმარებელს აჩვენო მსგავსი
# ფორმით და უთხრა რომ გამოიცნოს სიტყვა და ჩაწეროს სრულად, თუ გამოიცნო
# “გამარჯვება” თუ ვერ გამოიცნო ვერცერთი სიტყვა “დამარცხდი”, ერთის
# გამოცნობის შემთხვევაში “50%”

# import random
#
# # 10 სიტყვა
# words = ["Dog", "Cat", "Horse", "Cow", "Sheep", "Lion", "Elephant", "Bear", "Rabbit", "Coat"]
#
# # 2 სიტყვის შემთხვევითობის პრინციპით არჩევა
# select_words = random.sample(words, 2)
# point = 0
#
#
# for word in select_words:
#     remove = random.sample(range(len(words)), 2)
#     new_word = ""
#
#     for x in range(len(word)):
#         if x in remove:
#             new_word += "..."
#         else:
#             new_word += word[x]
#
#     print("გამოიცანი სიტყვა: ", new_word)
#
#     user_answer = input("შენი პასუხი: ")
#
#     if user_answer == word:
#         print("სწორია ")
#         point += 1
#     else:
#         print("არასწორია")
#
#     # ბოლო შედეგი
#     print("შედეგი:")
#
#     if point == 2:
#         print("შენ გაიმარჯვე")
#     elif point == 1:
#         print("50%")
#     else:
#         print("ვერ გამოიცანი")