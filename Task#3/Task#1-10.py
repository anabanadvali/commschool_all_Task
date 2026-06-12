#1

# print("გამარჯობა თქვენ იმყოფებით მაღაზია SpaceX-ში")
# products = {"რაკეტა":15000,"ხომალდი":25000,"ჩაფხუტი":500}
# print(products)
# print("პროდუქტის კალათში დასამატებლად აირჩიეთ შესაბამისი ციფრი: რაკეტისთვის - 1, ხომალდ - 2, ჩაფხუტი - 3, ვაჭრობის დასრულება - 4, მაღაზიიდან გასვლა - 5")
# market_sum = 0
# # market_sum2 = list(products.values())[1]
# # print(market_sum2)
# while True:
#     user_choise = int(input("აირჩიეთ: "))
#     if user_choise == 1:
#         market_sum += 1500
#         print("კალათაში დაემატა რაკეტა! კალათში ნივთების ღირებულება",market_sum,"$")
#     elif user_choise == 2:
#         market_sum += 25000
#         print("კალათაში დაემატა ხომალდი! კალათის ჯამი", market_sum,"$")
#     elif user_choise == 3:
#         market_sum += 500
#         print("კალათაში დაემატა ჩაფხუტი! კალათის ჯამი", market_sum, "$")
#     elif user_choise == 4 and market_sum > 0:
#         print("ჯამური გადასხდელი თანხა" f'{market_sum},"გილოცავთ შენაძენს')
#     elif user_choise == 4 and market_sum == 0:
#         print("თქვენ არ გაქვთ კალათში ნივთები")
#         break
#     else:
#         print("კარგად იყავი!")
#         break
from curses.ascii import isdigit
from statistics import quantiles

#2

# for x in range (1,21):
#     if x % 2 == 0:
#         print(x,"ლუწი")
#     else:
#         print(x,"კენტი")


# x = 1
# while x <= 20:
#     if x % 2 == 0:
#         print(x,"ლუწი")
#     else:
#         print(x,"კენტი")
#     x += 1

#3

# Students = {
# "Ana": [89,66,12,75,11],
# "Giorgi": [67,72,90,91,55],
# "Levant": [49,36,88,98,34],
# "Veronika": [99,88,32,65,99],
# "Nika": [77,81,41,73,99]
# }
# # print(Students)
#
# Ana = sum(Students["Ana"]) / len(Students["Ana"])
# print(Ana)
# Giorgi = sum(Students["Giorgi"]) / len(Students["Giorgi"])
# print(Giorgi)
# Levant = sum(Students["Levant"]) / len(Students["Levant"])
# print(Levant)
# Veronika = sum(Students["Veronika"]) / len(Students["Veronika"])
# print(Veronika)
# Nika = sum(Students["Nika"]) / len(Students["Nika"])
# print(Nika)
#
# point = 50.2
# if point > 0 and point < 51:
#     print("დაბალი")
# elif point > 51 and point < 71:
#     print("საშუალო")
# else:
#     print("მაღალი")


#4

# while True:
#     customer = input("შეიყვანეთ თქვენი ასაკი: ")
#     if not(customer.isdigit()):
#         print("შეყვანილი მონაცემი არასწორია! შეიყვანეთ მხოლოდ ციფრი")
#         continue
#     age =int(customer)
#     current_year = 2026
#     birth_year = current_year - age
#     print(f"შენი დაბადების წელი არის: {birth_year}")
#     break

#5

# mylist = range(100)
# print(list(range(100)))

# for mylist in range(100):
#     number_square = mylist ** 2
#     print(number_square)
# #
# for mylist in range (100):
#     number_cube = mylist ** 3
#     print(number_cube)

#6

# for x in range(1, 11):
#     for y in range(1, 11):
#         z = x * y
#         print(z, end="\t")
#     print()

#7

# numbers = [1, 2, 3, 4]
# total = 0
#
# for n in numbers:
#     total += n
# print("Total:", total)

#8

# data = ["5", 0, "3", True, "", 2, "x", False]
# total = 0
#
#
# for i in data:
#     if type(i) == str and i.isdigit():
#         total += int(i)
#     elif type(i) == int and not type(i) == bool:
#         total += int(i)
# print(total)


#9

# transactions = {
# "გიო": "100",
# "ნიკა": 50,
# "აკაკი": "30a",
# "ლევანი": 0,
# "ანა": "70",
# "მარი": True
# }
# total = 0
#
#
# for x in transactions.values():
#     if str(x).isdigit():
#         total += int(x)
#     elif x == True:
#         total += x
# print(total)

#10

# mynumber = "5"
# countnumber = 0
#
# while True:
#     customer_number = input("გამოიცანი ჩემს მიერ ჩაფიქრებული რიცხვი 0-დან 51 მდე დიაპაზონიდან: ")
#     if customer_number == "exit":
#         break
#     elif customer_number.isdigit and (customer_number > "51" or customer_number < "0"):
#         countnumber += 1
#         print("რიცხვი ცდება არეალს")
#     elif customer_number.isdigit and customer_number != "5":
#         countnumber += 1
#         print("ვერ გამოიცანი! კიდევ სცადე")
#     elif customer_number.isdigit and customer_number == "5":
#         countnumber += 1
#         print("გილოცავ გამოიცანი", mynumber, "რიცხვი", "მცდელობა:", countnumber)
#         break
