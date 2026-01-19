# What is Function ->
# A function in a python is a block of reusable code that perform a specific task.

# Why use Function ->
# A function helps to reduce :-
    #  1.Reduce code repetation
    #  2 .improve readablilty
    #  3. Make code modular
    #  4. Easy debugging and testing
    #  5. Save time and efforts

# Types of Function ->
    # 1. Build-in function
    # 2. User-defined function

# 1. Built-in functions :-  print, sum, len, etc ,etc.
# 2. User-defined function :- function created by programmer.

# # 1) Addition of two numbers
# b = 10
# g = 20
# f = b + g
# print(f)
# # use of function
# def abc():
#     a = 10
#     b = 20
#     c = a + b
#     print(c)
# abc()

# # ** 2) IMP Factorial
# def fact():
#     num = [1,2,3,4,5]
#     fact = 1
#     #for i in range(1,6):
#     for i in num:
#         fact = fact * i
#     print(fact)
# fact()
# #        ##### OR #####
# def fact(n): #(5,4,3,2,1)
#     if n == 1:
#         return 1
#     else:
#         return n * fact(n-1)
# print(fact(5))

# # 3) Default Parameter
# # You can provide default values for parameters:
# def greet(name="User"):
#     print(f"Hello, {name}!")
# greet()         # Output: Hello, User!
# greet("Alice")  # Output: Hello, Alice!

# # **IMP 4) Reverse a String using Function
# def rev_str(a):
#     b=""
#     for i in range(len(a)-1, -1, -1):
#         b = b + a[i]
#     print(b)
# rev_str("welcome")

#             ########  OR  ##########

# def reverse_string():
#     s = input("Enter a string: ")
#     rev = ""
#     for ch in s:
#         rev = ch + rev
#     print("Reversed string:", rev)
# reverse_string()

# # Using inbuilt
# def rev():
#     str = input("Enter a string: ")
#     print(str[::-1])
# rev()

# # **IMP 5) Reverse a list using Function
# def rev_list(a):
#     b=[]
#     for i in range(len(a)-1, -1, -1):
#         b.append(a[i])
#     print(b)
# rev_list([1,2,3,4,5])

# # 6) Print odd even numbers using function
# def even_odd():
#     n=int(input("Enter a Number: "))
#     if n%2==0:
#         print(n," is a Even no ")
#     else:
#         print(n,"is a Odd No")
# even_odd()

# # 7) Check if a string is Palindrome or not
# def palindrome():
#     s = input("Enter a String: ") 
#     rev = s[::-1]
#     if s == rev:
#         print("String is palindrome")
#         print("palindrome string: ",rev)
#     else:
#         print("String is  not palindrome")
# palindrome()

# # 8) Calculator using function
# def calculator():
#     n1 = int(input("Enter number1: "))
#     n2 = int(input("Enter number2 : "))
#     operation = input("Enter a operation to perform ( + , - , * , / , %): ")
#     if operation == "+":
#         print(n1 + n2)
#     elif operation == "-":
#         print(n1 - n2)
#     elif operation == "*":
#         print(n1 * n2)
#     elif operation == "/":
#         print(n1 / n2)
#     elif operation == "%":
#         print(n1 % n2)
#     else:
#         print("Invalid operation!!!, enter valid operation")
# calculator()

# # 9) calculate the area by using default argument
# def area(n = 4):
#     sqr = n * n
#     print(f"Area of square is: {sqr}")
# area()
# area(2)

# # 10) Prime number using Function
# def prime(n):
#     if n <= 1:
#         return False
#     for i in range(2, n):
#         if n % i == 0:
#             return False
#     return True
# n = int(input("Enter a number: "))
# print("prime" if prime(n) else "Not prime")


# # variable argument in function
# def largest(a,b,c,d):
#     return max(a,b,c,d)
# print(largest(3,5,6,10))

# # *args -> it is used when you have to assign multiple values to one parameter
# def sum_all(*numbers):
#     return sum(numbers)
# print(sum_all(1,2,3,4,20,30,40,203,54,342,234234,23423,4234234))

# # **kargs for variable number of keyword arguments (used mainly where key-value is used to store multiple key-value)
# def show_all(**info):
#     for key, value in info.items():
#         print(key, value)
# show_all(name = "Alice", age = 25, course = "Python", name1 = "nikhil", city = "pune")


# # *Local variable -> can only access inside function only
# # a = 20  # this is global variable 
# def my_function():
#     y = 5 # local variable
#     print(y)

# y = my_function()
# print(y)  # Error! 'y' is not defined outside the function

# # *Global variable -> can be access outside the function
# # If you have to use global variable inside a function then use 'global' keyword to define global variable
# a = 10 #global variable
# def my_function():
#     global a #10
#     b = 10 + a #20 # local
#     print(b)
# my_function()
# print(a)
# print(b) # gives error because local variable cannot be access outside the function so the output comes '20' '10' and error as 'b is not defined'

# # Problem 1 -> ATM machine
# balance = 1000 #global variable
# def withdraw(amount):
#     global balance
#     if amount <= balance:
#         balance -= amount
#         print(f"Withdraw successful. Remaining balance: {balance}")
#     else:
#         print("Insufficient balance.")

# withdraw(200)
# print(f"Balance outside function: {balance}")

# # use of 'pass' keyword 
# def my_function():
#     pass
#     # Placeholder for future implementation

# for i in range(10):
#     if i % 2 == 0:
#         print(i)  
#     else:
#         pass
#         # print(i) # Do nothing if i is odd

# my_function()

# # Count vowels in String 
# def vowel(s):
#     vowels = 'aeiouAEIOU'
#     count = 0 
#     for i in s:
#         if i in vowels:
#             count += 1
#     return count
# print(vowel("abcdefghijklmn"))






#                          ########  Lambda Function  ########


# Lambda -> 
# A lambda function is a small anonymous function(a function without a name)
# 1. It's mainly used for short and simple logic 
# 2. For one time use 
# 3. It can have multiple arguments but it returns only one single expression
# 4. for temporary functions
# 5. Commonly used with functions like map(), filter(), and reduce().
# 6. We cannot use 'return' keyword in lambda function
# synatx :- lambda arguments : expression

# # 1) Square of a number
# square = lambda x: x * x
# print(square(5))  # Output: 25

# # 2) lambda vs normal function
# # normal function
# def add(a, b):
#     return a + b
# print(add(3,6))

# # lambda function
# add = lambda a, b: a + b
# print(add(3,9))

# # 3) pass multiple value return in lambda function
# add = lambda x, y : (x + y, x - y)
# a, s = add(4, 5) # a, s are variables used to store values 
# print(a)
# print(s)

# # 4) Default keyword argument
# a = lambda x, y = 2 : x + y
# print(a(2))

# # 5) Odd-Even using lambda function
# even = lambda x: True if x % 2 == 0 else False
# odd = lambda x: True if x % 2 != 0 else False
# print(even(4))  # Output: True
# print(even(5))  # Output: False
# print(odd(5))   # Output: True
# print(odd(4))   # Output: False

# # 6) Reverse a string and find palindrome of string using lambda 
# str = "ababa++"
# rev_str = lambda x: True if str == x[::-1] else False
# print(rev_str(str))




#                          ########  Map Function  ########


# map() function ->
# The map() function applies a function to each element in an 
# iterable (like a list or tuple)
# and returns a map object (which is an iterator).
# Syntax :- map(function, iterable)

# # 1. Square of all elements
# numbers = [1, 2, 3, 4]
# result = list(map(lambda x: x * x, numbers))
# print(result)  # Output: [1, 4, 9, 16]

# # 2. Convert strings to uppercase
# names = ["ram", "sham", "geeta"]
# result = list(map(lambda x: x.upper(), names))
# print(result)  # Output: ['RAM', 'SHAM', 'GEETA']

# # 2. Convert list integer to string using map
# names = [1, 2, 3]
# result = list(map(str , names))
# print(result)  # Output: ['1', '2', '3']





#                   ########  Filter Function  ########


# filter() function ->
# The filter() function selects elements from an iterable based on a condition defined by a function.
# It returns the result in the form of 'True' and 'False'

# # 1. Filter failing marks from a list
# marks = [30, 40, 60, 70, 67, 66]
# def feling(marks):
#     return marks < 60
# result = filter(feling, marks)
# print("faling marks are: ",list(result))  # Output: faling marks are: [30, 40]

# # 2. Filter even numbers from a list
# numbers = [1, 2, 3, 4, 5, 6]
# result = list(filter(lambda x: x % 2 == 0, numbers))
# print(result)  # Output: [2, 4, 6]

# # 3. Marks greater than 50
# marks = [45, 78, 90, 32, 60]
# result = list(filter(lambda x: x > 50, marks))
# print(result)  # Output: [78, 90, 60]





#                     ########  Reduce Function  ########



# reduce() function ->
# The reduce() function from the functools module applies a binary function cumulatively to the items of
# an iterable, reducing it to a single value.
# Syntax :- reduce(function, iterable)

# from functools import reduce

# # 1. Product of all elements in a list
 
# from functools import reduce
# numbers = [1, 2, 3, 4]
# result = reduce(lambda x, y: x * y, numbers)
# print(result)  # Output: 24

# 2. Find the maximum element in a list

# from functools import reduce
# numbers = [5, 2, 9, 1, 7]
# result = reduce(lambda x, y: x if x > y else y, numbers)
# print(result)  # Output: 9




# def func(x=[]):
#     x.append(1)
#     return x
# print(func())
# print(func())

# def gen():
#     yield 1
#     yield 2
# g = gen()
# print(next(g))
# print(next(g))
# print(next(g))