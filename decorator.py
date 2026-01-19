# Decorator is a design pattern in python that allows 
# a user to add new functionality to an existing function or method without modifying its original code.

# Why we use decorators? ->
# 1. Avoid code duplication.
# 2. Decorators are possible in python because functions are first-class objects in Python.
# 3. Function can be passed as a argument.
# 4. Functions can be returned from another function.
# 5. Nested functions are allowed.

# Real time use cases of decorators ->
# 1. Authentication in web frameworks.
# 2. Logging.

# # Example 1
# def my_deco(say_hello):
#     def wrapper():
#         print("Before calling hello")
#         say_hello()
#         print("After calling hello")
#     return wrapper

# def second_deco(say_hello):
#     def wrapper():
#         print("=== Extra functionality added===")
#         say_hello()
#         print("=== End of extra functionality ===")
#     return wrapper

# @second_deco    # This will run first
# @my_deco        # Then this will be wrapped

# def say_hello():
#     print("Hello, Team!")

# say_hello() 

# # 2. Convert the lower case to upper case 
# def upper_case_decorator(func):
#     def wrapper():
#         result = func()                  # call original function
#         modified = result.upper()        # convert to uppercase
#         return modified
#     return wrapper

# @upper_case_decorator
# def greet():
#     return "hello team, welcome to django class"

# print(greet())

# # 3. Addition of 2 numbers
# def add_deco(add):
#     def wrapper(a, b):
#         print("Before performing Addition: ")
#         result = add(a, b)
#         print("After performing Addition: ")
#         return result
#     return wrapper

# @add_deco
# def add(a, b):
#     return a + b

# print("Result:",add(2, 3))        