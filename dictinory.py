# Dictionary ->
# 1. dictionary is mutable
# 2. It is unordered collections of data 
# 3. Stores value in key-values pairs format
# 4. In Dictionary key must be unqiue and value can be duplicate.

# Key characteristics
# 1. key-value pairs
# 2. mutable
# 3. unordered(for older version) and ordered (for latest version)
# 4. duplicate value allowed

# Why dictionary is important in industry  ->
# 1. API response (JSON)
# 2. Database record
# 3. Configurations files
# 4. User profile




# # 1) Accessing values
# # my_dict = {'name': 'John' , 'age': 30 , 'city': 'New York'}
# print(my_dict['name'])
# print(my_dict['age'])

# # Adding or updating Items
# # To add a new key-value pair or update an existing value, simply assign the value to the key



# # 2) Adding a new Item
# my_dict = {'name': 'John' , 'age': 30 , 'city': 'New York'}
# my_dict['na'] = "DYPATIL"
# print(my_dict)



# # 3) Updating an existing Item
# my_dict = {'name': 'John' , 'age': 30 , 'city': 'New York'}
# my_dict['age'] = 31
# print(my_dict)



# # 4) Removing Items
# # You can remove items using the del keyword or the pop() method.
# # Using del to remove a key-value pair
# my_dict = {'name': 'John' , 'age': 30 , 'city': 'New York'}
# del my_dict['city']
# print(my_dict)

# # Using pop() to remove an item and get its value
# age = my_dict.pop('age')  # Remove 'age' and returns its value
# print(age)



# # 5) Checking if a key Exists
# # You can check if a key exists in the dictionary using the 'in' keyword.
# # Check if name exists
# my_dict = {'name': 'John' , 'age': 30 , 'city': 'New York'}
# if 'name' in my_dict:
#     print(" Name Exists")



# # 6) Getting Keys, Values, and Items
# # keys : Get a list of all keys  (for ex. dictionary_name.keys()).
# # values : Get a list of all values (for ex. dictionary_name.values()).
# # items : Get a list of all key-value pairs (for ex. dictionary_name.items()).

# my_dict = {'name': 'John' , 'age': 30 , 'city': 'New York'}
# print(my_dict.keys())
# print(my_dict.values())
# print(my_dict.items())



# # 7) Clearing all Items
# # To clear all items from the dictionary, use the clear() method.
# my_dict = {'name': 'John' , 'age': 30 , 'city': 'New York'}
# my_dict.clear()
# print(my_dict) # output: {}



# # **IMP  8) Merging Dictionaries
# # To merge two dictionaries, you can use the update() method.

# dict1 = {'name': 'John'}
# dict2 = {'age': 30 }
# dict1.update(dict2)   # dict1 now contains both name and age
# merge = dict1 | dict2   # OR(|) operator can be used to merge two dictionaries
# print(merge)
# print(dict1)


# # 9) Nested Dictionaries
# # You can have dictionaries inside other dictionaries (nested dictionaries)

# nested_dict = {
#     'person': {'name': 'John', 'age': 31},
#     'address': {'city': 'New york', 'zip': '1001'}
# }
# print(nested_dict)
# print(nested_dict['address']['zip'])  # Access value from nested dictionary


# # **IMP  10) Getting Default Values
# # Use get() to access a value and avoid KeyError. If the Key doesn't exist, it returns None ( or a default value if provided).
# a  = {'ni': "nikhil" , "av": "avanti"}
# my_dict = {'name': 'John' , 'age': 30 , 'city': 'New York'}
# name = my_dict.get('name' , 'Unknown')
# # if 'name' doesn't exist, return 'Unknown'
# na = my_dict.get("na")
# print(na)
# print(name)


# # 11) Copy a dictionary
# org_dict = {'name': 'john'}
# copied_dict = org_dict.copy()
# print(copied_dict)  #output: {'name': 'john'}


# # Scenarios:-

# # Verify username and password are correct to allow access
# auth_dict = {"abc": "12345"}
# user = input("Enter username: ")
# pas = input("Enter password: ")
# #if user.get("admin") == "12345":
# if user in auth_dict and auth_dict[user] == pas:
#     print("Access Allowed")
# else:
#     print("Access Denied")


# # Rmployee Salary Increment
# # Increase salary by 10%.
# salary = {"A": 30000, "B": 40000}
# for i in salary:
#     salary[i] += salary[i] * 0.10
# print(salary)


# #  Shopping Cart
# # Calucate total bill.
# cart = {'laptop': 50000, 'mouse': 500}
# print(sum(cart.values()))


# # Inventory Management
# Scenario: Update stock after sale.
stock = {"Pen": 20}
sold = {"pen": 15}
for k in sold:
   stock[k] -= sold[k]
   #     OR
stock = stock["Pen"] - sold["pen"]
print(stock)

