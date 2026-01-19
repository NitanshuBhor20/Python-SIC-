# attend=['present','absent','present','present','absent','absent','present']
# p_count=attend.count('present')
# a_count=attend.count('absent')
# print(p_count)
# print(a_count)

# # existence of tuple 
# a = (1,2,3,4,5,6,7,8,9)
# n = 5
# if n in a:
#     print(n)
# else:
#     print("Error")

# a = (1,2,3,4,5,6,7,8,9)
# print(a[5])

# a = (1,2,3,4,5,6,7,8,9)
# print(a[-1])

# a = (1,2,3,4,5,6,7,8,9)
# print(a[1:5])

# Find students not present today
# std = {"Rahul","neha","om","karan"}
# pre = {"Rahul"}
# ab = std - pre
# print(ab)

# Find Mutual friends
# std = {"Rahul","neha","om","karan"}
# pre = {"Rahul","John","sumit"}
# mut = std & pre
# print(mut)

# Ensure username is unique
# username = {"Nik","Sam","shivam"}
# new_user = "Nik"
# new_user = "sumit"
# if username == new_user:
#     print("Already exists")
# else:
#     username.add(new_user)
# print(username)

# # swap two numbers without temp
# a = 10
# b = 20
# a = a+b
# b = a-b
# a = a-b
# print(a)
# print(b)

# c = 10
# d = 20
# c = c*d
# d = c/d
# c = c/d
# print(c)
# print(d)

# Remove Duplicate word from sentence 
# sen = "Python is powerful and python is fast"
# dup = sen.split()
# print(set(dup))

# 4) Check for substring
# str = "python is programming language"
# print('python' in str)
# print('language' not in str)
 





# # Reverse a list without inbuilt
# a = [5,6,8,6,3]
# b = []
# for i in range(len(a) -1, -1, -1):
#     b.append(a[i])
# print(b)

# # Reverse a string without inbuilt
# a = "hello"
# b = ''
# for i in range(len(a) -1, -1, -1):
#     b = b + a[i]
# print(b)

# # for loop to modify the original list for square
# p = [1,2,3,4,5,6,8,9,12]
# for i in range(len(p)):
#     p[i] = p[i] * 2
# print(p)

# # Loop Through a list and check for a specific Item
# fruits = "Apple","Banana","Chikku","Orange"
# item_to_find = "Chikku"
# for fr in fruits:
#     if fr == item_to_find:
#         print(f"{item_to_find} Item is found")
#         break
# else:
#     print(f"{item_to_find} Item is not found")

# # Cube of list and storing it in another list
# l = [1,2,3,4,5,6,7,8,9,10,11,12]
# nl = []
# for i in range(1,13):
#     nl.append(i * i * i)
# print(l)
# print(nl)

# # Flattening a list of lists (Created a single list by combining multiple sublist)
# l = [[1,2,3],[4,5,6],[8,9,1,2]]
# flattening = []
# for subl in l:
#     for item in subl:
#         flattening.append(item)
# print(flattening)

# # Find the second highest number in list
# l = [1,2,3,4,5,6,8,9,5,1,25,56]
# high = 0
# for i in l:
#     if i > high:
#         high = i
# l.remove(high)
# sec_high = 0
# for i in l:
#     if i > sec_high:
#         sec_high = i
# # print(high)
# print(sec_high)

# While loop:----

# # using break keyword
# i = 0
# while i < 11:
#     print(i)
#     if i == 5:
#         break
#     i += 1

# # using continue keyword
# i = 0
# a = "pythonProgramming"
# while i < len(a):
#     if a[i] == 'p':
#         i += 1
#         continue
#     print(a[i])
#     i += 1

# # factorial of number
# def fact(n):
#     if n == 1:
#         return 1
#     else:
#         return n * fact(n-1)
# print(fact(5))

# # default parameter
# def greet(name="user"):
#     print(f"hello {name}")
# greet()
# greet("Welcome")

# # Reverse a string using function
# def rev(str):
#     new_str = ''
#     for i in range(len(str)-1,-1,-1):
#         new_str = new_str + str[i]
#     print(new_str)
# rev("PCU")

# def rev():
#     str = input("Enter a string")
#     print(str[::-1])
# rev()

# def rev_str():
#     str = input("Enter a string ")
#     ch = ''
#     for rev in str:
#         ch = rev + ch
#     print(ch)
# rev_str()

# # reverse a list using function
# def rev_list(l):
#     nl = []
#     for i in range(len(l)-1,-1,-1):
#         nl.append(l[i])
#     print(nl)
# rev_list([1,2,3,4,5])

# # even odd number using function
# def even_odd(n):
#     if n %2==0:
#         print(n," is even number")
#     else:
#         print(n," is odd number")
# even_odd(12)

# # check palindrome using function
# def pal(str):
#     rev = ''
#     rev = str[::-1]
#     if str == rev:
#         print(str," is palindrome")
#     else:
#         print(str," is not palindrome")
# # pal("pcu")
# pal("pcp")

# # calculator using function
# def cal():
#     n1 = int(input("Enter n1: "))
#     n2 = int(input("Enter n2: "))
#     op = input("Enter a operation from '+' '-' '*' '/' '%':- ")
#     if op == '+':
#         print("Addition is: ",n1+n2)
#     elif op == '-':
#         print("Subtraction is: ",n1-n2)
#     elif op == '*':
#         print("Multiplication is: ",n1*n2)
#     elif op == '/':
#         print("Division is: ",n1/n2)
#     elif op == '%':
#         print("Moduls is : ",n1%n2)
#     else:
#         print("Please enter correct operation from given!!.....")
# cal()

# # calculate area using function
# def area( r=2):
#     area_cir = 3.14 * r * r
#     print(f"Area of circle is: {area_cir}")
# area()
# area(3)

# # prime number using function
# def prime(n):
#     if n <= 1:
#         return False
#     for i in range(2,n):
#         if n %2==0:
#             return False
#     return True
# n = int(input("Enter a number: "))
# print("Is a prime number" if prime(n) else "Not a prime number")

# # Atm machine using function
# balance = 1500
# def atm(amount):
#     global balance
#     if amount < balance:
#         balance -= amount
#         print(f"Withdrawal successfull, remaining balance is : {balance}")
#     else:
#         print("Insufficient balance")
# atm(650)

# print(balance)  # Error it should show global balance amount i.e. 1500 but shows remaining balance


# # sqaure of number using lambda
# square = lambda x: x * x
# print(square(14))

# # add 2 numbers
# add = lambda a,b: a+b
# print(add(12,13))

# # default value
# add = lambda x , y = 5: x+y
# print(add(9))
# print(add(1,2))

# # even odd using lambda
# odd = lambda x: x%2!=0    # or odd = lambda x:true if x%2!=0 else false
# even = lambda y: y%2==0   # or even = lambda y: true if y%2==0 else false
# print(odd(2))
# print(even(2))

# # reverse a string using lambda
# str = "ababab+12"
# rev = lambda x: True if str == x[::-1] else False
# print(rev(str))

# # square of list numbers using map
# numbers = [1,2,3,4,5]
# square = list(map(lambda x: x*x,numbers))
# print(square)

# # convert to upper case
# l = ["abc","pqr","xyz"]
# result = list(map(lambda x: x.upper(), l))
# print(result)

# # convert list to str
# lst = [1,2,3,4]
# st = list(map(str, lst))
# print(st)

# # fail stude.nt marks using filter
# marks = [30, 40, 60, 78, 56, 66]
# def feling(marks):
#     return marks < 60
# result = filter(feling, marks)
# print("faling marks are: ",list(result)) 

# # filter even number 
# lst = [1 , 2 , 3 , 4 , 5 , 6]
# even = list(filter(lambda x: x%2==0, lst))
# print(even)

# # marks greater than
# marks = [25,15,35,45,89,65,33,45,26]
# gre = list(filter(lambda x: x > 30, marks))
# print(gre)