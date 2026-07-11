# Task#1
from math import hypot
from multiprocessing.connection import default_family
from unittest import skipIf


# maze = [
#     ["S", ".", "#", ".", "."],
#     ["#", ".", "#", ".", "#"],
#     [".", ".", ".", ".", "."],
#     ["#", "#", "#", ".", "#"],
#     [".", ".", ".", ".", "E"]
# ]
#
# row = 0
# column = 0
#
# print("შენი მიზანია მიაღწიოთ E წერტილამდე")
#
# while True:
#     direction = input("რომელ მხარეს გსურთ გადაადგილება? მაღლა, დაბლა, მარცხნივ, მარჯვნივ.\n")
#
#
#     if direction == "მაღლა":
#         row -= 1
#     elif direction == "დაბლა":
#         row += 1
#     elif direction == "მარცხნივ":
#         column -= 1
#     elif direction == "მარჯვნივ":
#         column += 1
#     else:
#         print("არასწორად ჩაწერეთ, სცადეთ ახლიდან")
#         continue
#
#     if maze[row][column] == "#":
#         print("თქვენ შეეჯახეთ კედელს! (#)")
#         row = 0
#         column = 0
#     elif maze[row][column] == "E":
#         print("გილოცავთ შენ წარმატებით გაიარე ლაბირინთი")
#     else:
#         print("სწორი სვლაა, განაგრძეთ!")

# Task#2

# class Hero:
#     def __init__(self, name, hp, skills):
#         self.name = name
#         self.hp = hp
#         self.skills = skills
#
# templates = {
#     "გიგანტი": [150, [20, 25, 10]],
#     "სწრაფი":  [90, [30, 25, 15]],
#     "მოქნილი": [100, [23, 26, 18]],
#     "აქილევსი": [120, [25, 20, 15]],
#     "პითონისტი": [110, [35, 25, 20]],
# }
#
# choice1 = input("მოთამაშე 1, აირჩიე გმირი:\n")
# player1 = Hero(choice1, templates[choice1][0], templates[choice1][1])
#
# choice2 = input("მოთამაშე 2, აირჩიე გმირი:\n")
# player2 = Hero(choice2, templates[choice2][0], templates[choice2][1])
#
# print(f"ბრძოლა დაიწყო: {player1.name} vs {player2.name}")
#
# while player1.hp > 0 and player2.hp > 0:
#     # პირველი მოთამაშის სვლა
#     print(f"მოთამაშე 1 ({player1.name}) skills: 1, 2, 3, (ძალები: {player1.skills})")
#     skill1 = int(input("აირჩიე skill: ")) - 1
#     player2.hp -= player1.skills[skill1]
#     print(f"{player2.name}-ს დარჩა {player2.hp} სიცოცხლე")
#     if player2.hp <= 0:
#         print(f" {player1.name}-მა გაიმარჯვა")
#         break
#     # მეორე მოთამაშის სვლა
#     print(f"({player2.name})-ის skills: 1, 2, 3 (ძალები: {player2.skills})")
#     skill2 = int(input("აირჩიე skill: ")) - 1
#     player1.hp -= player2.skills[skill2]
#     print(f"{player1.name}-ს დარჩა {player1.hp} სიცოცხლე")
#
#     if player1.hp <= 0:
#         print(f"{player2.name}-მა გაიმარჯვა")
#         break

# Task#3

# from abc import ABC, abstractmethod
#
# class Earth(ABC):
#     def __init__(self, zone_name):
#         self.zone_name = zone_name
#         self.__oxygan_level = 21
#
#     @property
#     def oxygan_level(self):
#         return self.__oxygan_level
#
#     @oxygan_level.setter
#     def oxygan_level(self, value):
#         if 0 <= value <= 100:
#             self.__health_level = value
#
#     @abstractmethod
#     def show_info(self):
#         pass
#
# class NatureConditions:
#     def __init__(self, climate):
#         self.climate = climate
#
#     def get_climat_info(self):
#         return self.climate
#
# class Lithosphere(Earth):
#     def __init__(self, zone_name, mountains_count):
#         super().__init__(zone_name)
#         self.mountains_count = mountains_count
#
#     def show_info(self):
#         return (f"ზონა {self.zone_name} (ლითოსფერო). მთების რაოდენობა {self.mountains_count}")
#
# class Hydrosphere(Earth):
#     def __init__(self, zone_name, water_type):
#         super().__init__(zone_name)
#         self.water_type = water_type
#
#     def show_info(self):
#         return f"ზონა: {self.zone_name} (ჰიდროსფერო). წყლის ტიპი: {self.water_type}"
#
# class Biosphere(Earth, NatureConditions):
#     def __init__(self, zone_name, climate, species_count):
#         Earth.__init__(self, zone_name)
#         NatureConditions.__init__(self, climate)
#         self.species_count = species_count
#
#     def show_info(self):
#         return f"ზონა {self.zone_name} (ბიოსფერო). ბინადრობს {self.species_count} სახეობა."
#
# litho = Lithosphere("კავკასიონი", 200)
# hydro = Hydrosphere("მკვდარი ზღვა", "მარილიანი")
# bio = Biosphere("ამაზონის ტყე", "ტროპიკული", "4 მილიონი")
#
# print(f"ჟანგბადის დონე ამაზონის ტყეში: {bio.oxygan_level}%")
# bio.oxygan_level = 22
# print(f"განახლებული ჟანგბადის დონე ამაზონის ტყეში: {bio.oxygan_level}%")
#
# print(bio.show_info(), bio.get_climat_info())
#
# elements = [litho, hydro, bio]
# for element in elements:
#     print(element.show_info())

# Task#4

# class Ingredient:
#     def __init__(self, name, effect):
#         self.name = name
#         self.effect = effect
#
# class Couldron:
#     def __init__(self):
#         self.ingredients = {
#             "ვაშლი": Ingredient("ვაშლი", "ხილის"),
#             "წყალი": Ingredient("წყალი", "სასმელი"),
#             "ღამურა": Ingredient("ღამურა", "ღამურის"),
#             "ბუმბული": Ingredient("ბუმბული", "ფრთოსანი"),
#             "ყვავილი": Ingredient("ყვავილი", "არომატი")
#         }
#     def mixing(self):
#         print(f"ქვაბში ჩასაყრელი ინგრედიენტებია: {','.join(self.ingredients.keys())}")
#
#         name1 = input("აირჩიეთ პირველი ინგრედიენტი: ")
#         name2 = input("აირჩიეთ მეორე ინგრედიენტი: ")
#
#         if name1 in self.ingredients and name2 in self.ingredients:
#             ing1 = self.ingredients[name1]
#             ing2 = self.ingredients[name2]
#
#             mixed = f"{ing1.effect} {ing2.effect}"
#
#             print("იხარშება")
#             print(f"თქვენ მიირეთ: {mixed}")
#
#         else:
#             print("ასეთი ინგრედიენტი არ გვაქვს საწყობში")
#
# my_couldron = Couldron()
# my_couldron.mixing()

# Task#5

# from abc import ABC, abstractmethod
#
# class Transport(ABC):
#     def __init__(self, speed, capacity, fuel):
#         self.speed = speed
#         self.capacity = capacity
#         self.__fuel = fuel
#
#     @property
#     def fuel(self):
#         return self.__fuel
#     def set_fuel(self, amount):
#         self.__fuel -= amount
#
#     @abstractmethod
#     def move(self):
#         pass
#
# class Car(Transport):
#     def move(self):
#         self.set_fuel(10)
#         return f"მანქანა მიდის. საწვავი {self.fuel}"
#
# class Bus(Transport):
#     def move(self):
#         self.set_fuel(20)
#         return f"ავტობუსი მიდის. საწვავი {self.fuel}"
#
# class Bike(Transport):
#     def move(self):
#         return f"ველოსიპედი მიდის საწვავის გარეშე"
#
# car = Car(120, 5, 50)
# bus = Bus(90, 50, 120)
# bike = Bike(20, 1, 0)
#
# print(car.move())
# print(bus.move())
# print(bike.move())






