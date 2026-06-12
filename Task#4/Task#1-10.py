#1 Task
# vowel="აეიოუ"
#
# while True:
#     x =  input("შემოიტანე სიმბოლო" " ")
#     if x in vowel:
#         print("ხმოვანია")
#     else:
#         print("თანხმოვანია")
#     continue

#2 Task
# for x in range(10,0,-1):
#     print(x, end=" ")

#3 Task
# import random
# lst = [random.randint(1,20) for _ in range(10)] # ქმნის და ინახავს random მონაცემებს [1,4,2,3,6,5]
# print(lst)
#
# for x in list(lst):
#     lst.sort()
#     max_val1 = lst[-1]
#     print("მონაცემი 1:", max_val1)
#     max_val2 = lst[-2]
#     print("მონაცემი 2:", max_val2)
#     max_val3 = lst[-3]
#     print("მონაცემი 3:",max_val3)
#     break

#4 Task
# width = 2
# height = 5
#
# for x in range(width):
#     for y in range(height):
#         print("#", end=" ")
#     print()

#5?
# def math_operation(x, y):
#     print(x * y)
#     print(x // y)
#     print(x % y)
#     print(x ** y)
#     print(x + y)
#     print(x - y)
#     print(x / y)
#
#     if y != 0:
#         print(x // y)
#     else:
#         print("ნულზე გაყოფა არ შეიძლება!")
#
# x = int(input("შეიყვანეთ x:" " "))
# y = int(input("შეიყვანეთ y:" " "))
#
# math_operation(x, y)

# #6?
# def desh (width, height):
#     for x in range(width):
#         for y in range(height):
#             print("#", end=" ")
#
# desh(9, 1)

#7
# def in_str(text, symbol):
#     count = 0
#     for char in text:
#         if char == symbol:
#             count += 1
#     return count
#
# result = in_str("John and Jane Doe", "J")
# print(f"Character J in given string: {result} times")

#8
# def count_words(sentence):
#     words = sentence.split()
#     return len(words)
#
# result = count_words("რამდენიმე სიტყვა რომლის დათვლასაც ვაპირებთ")
# print(f"სიტყვების რაოდენობა წინადადებაში შეადგენს {result} -ს")

#9
# import random
#
# words = ['python']
#
# secret_word = random.choice(words)
# guessed_letters = ""
# attempts = 10
#
#
# while attempts > 0:
#     failed = 0
#     for char in secret_word:
#         if char in guessed_letters:
#             print(char, end=" ")
#         else:
#             print("_", end=" ")
#             failed += 1
#
#     if failed == 0:
#         print("\nგილოცავ! შენ გამოიცანი საიდუმლო სიტყვა")
#         break
#
#     guess = input("\n\nჩაწერე სიტყვა ან ასო, პატარა სიმბოლოებით: ").lower()
#     guessed_letters += guess
#
#     if guess == "exit":
#         break
#
#     if guess not in secret_word:
#         attempts -= 1
#         print(f"არასწორია {attempts}")
#         if attempts == 0:
#             print(f"თქვენ დამარცხდით: საიდუმლო სიტყვა იყო {secret_word}")


#10
# right = ">"
# left = "<"
# attempts = 5
#
# while attempts > 0:
#     failed = 0
#
# right_direction = input("\n\nჩაწერე კლავიატურის ორი მიმართულებიდან ერთ ერთი: ")

# import random
#
# choice_directions = ["left", "right"]
# compiuter_choice = random.choice(choice_directions)
#
# for attempt in range(5):
#     compiuter_choice = random.choice(choice_directions)
#     user_choice = input("აირჩე მიმართულება მარჯვენა ან მარცხენა: ")
#     if user_choice == "exit":
#         break
#     if compiuter_choice == user_choice:
#         print("სწორია! კიდევ სცადე:")
#     else:
#         print("შენ დამარცხდი")
#         break
# else:
#     print("გაიმარჯვე")









