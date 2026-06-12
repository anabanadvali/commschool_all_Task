#Task#1 SQL დავალება
# გამოიტანე ProductName, CategoryID, Unit, Price ცხრილი- “პროდუქტები
# სადაც ფასი მოთავსებული 18-სა და 25-ს შორის
# დაალაგე კლებადობით ფასის მიხედვით

# SELECT ProductName, CategoryID, Unit, Price FROM Products
# WHERE Price between 18 and 25
# ORDER BY Price DESC;


# #Task#2 SQL დავალება2
# გამოიტანე ყველა ველი, სადაც რაოდენობა ტოლია 15-ის ან 12-ის
# დაალაგე ზრდადობით ცხრილი - “OrderDetails”

# SELECT * FROM OrderDetails
# WHERE Quantity IN(12, 15)
# ORDER BY Quantity ASC;

#Task#3 მოცემულია JSON მასივი:
# data = [
# {"id": 1, "price": 50},
# {"id": 2, "price": 200},
# {"id": 3, "price": 150}
# ]
# #ამოიღე მხოლოდ ის პროდუქტები, რომელთა ფასი 100-ზე მეტია.
#
# result = []
#
# for item in data:
#     if item['price'] > 100:
#         result.append(item)

# print(result)

#Task#4 მოცემულია რთული JSON:
# data = {
# "company": {
# "departments": [
# {"name": "IT", "employees": [{"name": "Ana"}, {"name": "Beka"}]},
# {"name": "HR", "employees": [{"name": "Nino"}]}
# ]
# }
# }
#ამოიღე ყველა თანამშრომლის სახელი

# result = []
#
# for x in data["company"]["departments"]:
#     for y in x["employees"]:
#         result.append(y["name"])
# print(result)

#Task#5 მოცემულია სტუდენტების სია:
# data = [
# {"name": "Ana", "grades": [90, 80, 95]},
# {"name": "Beka", "grades": [70, 85, 88]},
# {"name": "Nino", "grades": [100, 95, 99]}
# ]
#
# #იპოვე სტუდენტი, რომელსაც აქვს საშუალო ქულის მიხედვით საუკეთესო შედეგი.
#
# student = ""
# max_avarage = 0
#
# for x in data:
#     avarage = sum(x["grades"]) / len(x["grades"])
#
#     if avarage > max_avarage:
#         max_avarage = avarage
#         student = x["name"]

# print(student, max_avarage)


# #Task6 მოცემულია კომპანიების სია:
# data ={
#     "companies": [
#     {
#         "name": "TechCorp",
#         "employees": [
#             {"name": "Ana", "salary": 3000},
#             {"name": "Beka", "salary": 4500}
#             ]
#         },
#         {
#             "name": "SoftPlus",
#             "employees": [
#                 {"name": "Nino", "salary": 5000},
#                 {"name": "Giorgi", "salary": 2500}
#             ]
#         }
#     ]
# }
# # იპოვე ყველა თანამშრომელი, რომლის ხელფასი მეტია 4000-ზე და დაბეჭდე
# # მათი სახელები + კომპანიის სახელი.
#
# # შევდივარ კომპანიების სიაში
# for company in data["companies"]:
#     # შევდივარ მიმდინარე კომპანიების თანამშრომლების სიაში
#     for employee in company["employees"]:
#         # ვამოწმებ არის თუ არა ხელფასი 4000-ზე მეტი
#         if employee["salary"] > 4000:
#             #ვბეჭდავ თანამშრომლის და კომპანიის სახელს
#             print(employee["name"], company["name"])

# Task7 გააგზავნე GET მოთხოვნა https://jsonplaceholder.typicode.com/users და
# დაბეჭდე პირველი მომხმარებლის სახელი.

# import requests
# # განვსაზღვრავ მისამართს
# url = "https://jsonplaceholder.typicode.com/users"

# # ვაგზავნი GET მოთხოვნას
# response = requests.get(url)

# # მიღებულ პასუხს გარდავქმნი python-ის სტრუქტურად json-ის დახმარებით
# data = response.json()
#
# first_user_name = data[0]["name"]
# print(first_user_name)

# Task8 გააგზავნე POST მოთხოვნა https://jsonplaceholder.typicode.com/posts და
# შექმენი ახალი პოსტი შემდეგი მონაცემებით:

# import requests
#
# url = "https://jsonplaceholder.typicode.com/posts"
#
# data = {
#     "title": "Test",
#     "body": "Hello World",
#     "userId": 5
# }
#
# response = requests.post(url, json=data)
# print(response.json())

#Task9 წამოიღე ყველა TODO task და დაბეჭდე მხოლოდ ის, სადაც "completed": False -
# https://jsonplaceholder.typicode.com/todos
# ბოლოს დათვალე რამდენი შეუსრულებელი ტასკია (რაოდენობაში)

# import requests
#
# url = "https://jsonplaceholder.typicode.com/todos"
#
# # მონაცემების წამოღება API-დან
# response = requests.get(url)
# todos = response.json()
#
# # ცვლადი შეუსრულებელი თასქებისთვის
# task_count = 0
#
# # ციკლით გადავივლი თითოეულ თასქს
# for task in todos:
#     # აქ ვამოწმებ არის თუ არა თასქი შეუსრულებელი
#     if task["completed"] == False:
#         print(task["title"])
#         # ვზრდი შეუსრულებელ თასქებს
#         task_count += 1
# print(f"შენი შეუსრულებელი თასქებია", task_count)

# Task10 ამოიღე ყველა პოსტი https://jsonplaceholder.typicode.com/posts, შემდეგ
# იპოვე ავტორის სახელი (users API-დან) და დაბეჭდე:
# "Post Title – Author Name"
# გამოიტანე მხოლოდ პირველი 5

# import requests
#
# # მონაცემების წამოღება
# posts = requests.get("https://jsonplaceholder.typicode.com/posts").json()
# users = requests.get("https://jsonplaceholder.typicode.com/users").json()
#
# # პირველი 5 ავტორის ამოღება
# # for user in users[:5]:
# #     print(user["name"])
#
# # პირველი 5 პოსტის ამოღება
# first_five_posts = posts[:5]
#
#
# # სათითაოდ უნდა გადავუარო 5 პოსტს
# for post in first_five_posts:
#     post_title = post["title"]
#     author_id = post["userId"]
#     author_name = ""
#
# for post in first_five_posts:
#     # ვეძებ მომხმარებელს ვისი id ემთხვევა პოსტის userId-ს
#     for user in users:
#         if user["id"] == post["userId"]:
#             author_name = user["name"]
#             print(author_name, post["title"])




