# 1) What is exception ? 

# A exception is an error that happens while the program is running.
# If we don't handle it the program stops suddenly.

# 2) What is exception handling ?

    #   1. A exception handling allows detect errors 
    #   2. Handle them properly.
    #   3. Prevent the program from crashing.

# 3) Types of exceptions ?

    #  1. ZeroDivision error.
    #  2. Value error (Invalid value).
    #  3. Type error (Use of wrong datattype).
    #  4. Index error.
    #  5. FileNotFound error.


# In python, exception handling is done using the try, except, else, finally block.
# In exception handling 'else' and 'finally' block is optional.
# here's a basic structure of exception handling:

# Ex:
# a = 10
# b = 0
# c = a / b         -> # Gives error on this line
# print(c)
# a = 10 / 0
# print(a)

# Use of each block :-

# try:
#     # Code that might raise an exception

# except ExceptionType:
#     # Code to handle the exception

# else:
#     # Code to run if no exception occurs

# finally:
#     # Code to run no always

# Examples :------

# # 1. Handling a Division by Zero Error :--

# try:
#     x = 10 / 0

# except ZeroDivisionError as e:
#     print("Divide by zero is not possible")
#     b = 30
#     print(b)

# else:
#     print("Division successful")
#     print(x)

# finally:
#     print("Execution completed")


# # 2. Handling a ValueError :--

# try:
#     x = int(input("Enter a number "))

# except ValueError as e:
#     print(e)
#     print("can't use string u can use only int")

# else:
#     print("Conversion successful")

# finally:
#     print("Execution completed.")


# # 3. Handling Multiple Exception :--

# try:
#     # some code that might raise multiple exceptions
#     x = int(input("Enter a number "))
#     result = 10 / x
#     print(result)

# except ValueError as e:
#     print(f"ValueError: {e}")

# except ZeroDivisionError as e:
#     print(f"ZeroDivisionError: {e}")

# else:
#     print("Division Successful")
#     print(result)

# finally:
#     print("Execution Completed")


# # 4. Handling IndexError in List Access

# try:
#     a = [1, 23, 24]
#     print(a[1])
#     print(a[8])

# except IndexError as e:
#     print(f"IndexError: {e}")

# else:
#     print("Indexed displayed")

# finally:
#     print("Execution Completion")


# # 5. Handling KeyError using dictionary

# try:
#     dict = { "name":"abc",
#             "age":"23",
#             "address": "Pune"}
#     print(dict["name"])
#     print(dict["phone number"])   # key 'phone number' does not exist

# except KeyError as e:
#     print(f"KeyError: {e}")

# else:
#     print("Key displayed")
#     print(dict)

# finally:
#     print("Execution Completion")


# # 6. Handling TypeError in Type Mismatch :--

# try:
#     # for a in 1234.567890:
#     #     print(a)

#         # OR 

#     s = "str"
#     b = 5
#     print(s + b)
    
# except TypeError as e:
#     print(f"TypeError: {e}")

# else:
#     print("Operation Successful.")

# finally:
#     print("Execution Completion.")