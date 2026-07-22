# #Task#1
# class Character:
#     def __init__(self, name, health, power):
#         self.name = name
#         self.health = health
#         self.power = power
#
#     def attack(self, enemy):
#         enemy.health -= self.power
#         print(f"{self.name} დაესხა თავს {enemy.name}-ს")
#         print(f"{enemy.name}-ს დარჩა {enemy.health} სიცოცხლე")
#
#         if enemy.health <= 0:
#             print(f"{enemy.name} დამარცხდა!")
#             print(f"{self.name} გაიმარჯვა!\n")
#
#
# class Warrior(Character):
#     def __init__(self, name):
#         super().__init__(name, 100, 40)
#
#
# class Mage(Character):
#     def __init__(self, name):
#         super().__init__(name, 80, 30)
#
#
# class Archer(Character):
#     def __init__(self, name):
#         super().__init__(name, 90, 35)
#
#
# print("Warrior vs Mage")
# warrior = Warrior("Giorgi")
# mage = Mage("Nika")
#
# while mage.health > 0:
#     warrior.attack(mage)
#
#
# print("Mage vs Archer")
# mage = Mage("Nika")
# archer = Archer("Ana")
#
# while archer.health > 0:
#     mage.attack(archer)
#
#
# print("Archer vs Warrior")
# archer = Archer("Ana")
# warrior = Warrior("Giorgi")
#
# while warrior.health > 0:
#     archer.attack(warrior)

#Task#2

# class Monster:
#     def __init__(self, name, monster_type, strength):
#         self.name = name
#         self.monster_type = monster_type
#         self.strength = strength
#
#     @classmethod
#     def create_from_level(cls, level, name):
#         if level <= 3:
#             return cls(name, "Helper Slime", 10)
#         elif level <= 6:
#             return cls(name, "Helper Wolf", 20)
#         else:
#             return cls(name, "Helper Dragon", 30)
#
#     def show_info(self):
#         print(f"სახელი: {self.name}, ტიპი: {self.monster_type}, ძალა: {self.strength}")
#
#
# monsters = [
#     Monster.create_from_level(1, "Alpha"),
#     Monster.create_from_level(2, "Beta"),
#     Monster.create_from_level(3, "Gamma"),
#     Monster.create_from_level(4, "Delta"),
#     Monster.create_from_level(5, "Epsilon"),
#     Monster.create_from_level(6, "Zeta"),
#     Monster.create_from_level(7, "Eta"),
#     Monster.create_from_level(8, "Theta"),
#     Monster.create_from_level(9, "Iota"),
#     Monster.create_from_level(10, "Kappa")
# ]
#
# for monster in monsters:
#     monster.show_info()

#Task#3

# import random
#
#
# class SlotMachine:
#     def __init__(self, symbols):
#         self.symbols = symbols
#
#     @staticmethod
#     def generate_symbol(symbols):
#         return random.choice(symbols)
#
#     @classmethod
#     def from_difficulty(cls, level):
#         if level == "easy":
#             return cls(["A", "B", "C"])
#         elif level == "medium":
#             return cls(["A", "B", "C", "D", "E"])
#         else:
#             return cls(["A", "B", "C", "D", "E", "F", "G"])
#
#     def spin(self):
#         s1 = self.generate_symbol(self.symbols)
#         s2 = self.generate_symbol(self.symbols)
#         s3 = self.generate_symbol(self.symbols)
#
#         print(f"[ {s1} | {s2} | {s3} ]")
#
#         if s1 == s2 == s3:
#             print("მოიგო!\n")
#         else:
#             print("წააგო!\n")
#
#
#
# print("Easy Level")
# easy_machine = SlotMachine.from_difficulty("easy")
# easy_machine.spin()
# easy_machine.spin()
#
# print("Medium Level")
# medium_machine = SlotMachine.from_difficulty("medium")
# medium_machine.spin()
# medium_machine.spin()
#
# print("Hard Level")
# hard_machine = SlotMachine.from_difficulty("hard")
# hard_machine.spin()
# hard_machine.spin()


#Task#4

# import random
#
# class Hero:
#     def __init__(self, name):
#         self.name = name
#         self.__health = 100
#         self.__score = 0
#
#     @staticmethod
#     def random_event():
#         return random.choice(["score", "health"])
#
#     @classmethod
#     def from_name(cls, name):
#         return cls(name)
#
#     def play(self):
#         event = self.random_event()
#
#         if event == "score":
#             self.__score += 10
#             print(f"{self.name} - ქულა გაიზარდა. Score: {self.__score}")
#         else:
#             self.__health -= 20
#             print(f"{self.name} - ჯანმრთელობა შემცირდა. Health: {self.__health}")
#
#     def get_health(self):
#         return self.__health
#
#
# class SuperHero(Hero):
#     def __init__(self, name, power):
#         super().__init__(name)
#         self.power = power
#
#
# hero = SuperHero("Ana", "Flying")
#
# print(f"გმირი: {hero.name}")
# print(f"ძალა: {hero.power}\n")
#
# while hero.get_health() > 0:
#     hero.play()

#Task#5

# import random
#
#
# class Card:
#     def __init__(self, rank, suit):
#         self.rank = rank
#         self.suit = suit
#
#     def __str__(self):
#         return f"{self.rank} of {self.suit}"
#
#
# class Deck:
#     def __init__(self, cards):
#         self.__cards = cards
#
#     @classmethod
#     def create_standard_deck(cls):
#         suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
#         ranks = ["A", "2", "3", "4", "5", "6", "7",
#                  "8", "9", "10", "J", "Q", "K"]
#
#         cards = []
#
#         for suit in suits:
#             for rank in ranks:
#                 cards.append(Card(rank, suit))
#
#         return cls(cards)
#
#     @staticmethod
#     def shuffle(cards):
#         random.shuffle(cards)
#
#     def deal_cards(self, count):
#         return self.__cards[:count]
#
#
# deck = Deck.create_standard_deck()
#
# Deck.shuffle(deck._Deck__cards)
#
# player_cards = deck.deal_cards(5)
#
# print("მოთამაშის კარტები:")
# for card in player_cards:
#     print(card)
#
# ranks = []
#
# for card in player_cards:
#     ranks.append(card.rank)
#
# if len(ranks) != len(set(ranks)):
#     print("\nარის ორი ერთნაირი კარტი.")
# else:
#     print("\nორი ერთნაირი კარტი არ არის.")