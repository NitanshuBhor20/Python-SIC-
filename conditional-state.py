# Conditional Satements in python allow you to execute different blocks of code based on certain conditions.
# They are fundamental for controlling the flow of a program.
# Types ->
# 1.if
# 2.elif
# 3.if-else
# 4.nested


# Elif statement
# m = int(input("Enter marks: "))
# if m >= 90:
#     print("Grade: A")
# elif m >= 75:
#     print("Grade: B")
# elif m >=50 and m <= 60:
#     print("Grade: C")
# else:
#     print("Grade: D")

# *IMP Postive-Negative using Nested loop 
# n = int(input("Enter number: "))
# if n != 0:
#     if n > 0:
#         print(n, "is positive")
#     else:
#         print(n, "is negative")
# else:
#     print(n, "is zero") 

# *IMP Even-odd number 
# n = int(input("Enter number: "))
# if n>0:
#     if n%2==0:
#         print("Even number")
#     else:
#         print("Odd number")
# else:
#     print("Negative number!.. Enter postive number!!!")

# Using Logical operator =>
# And - Both condition must be True
# Or - At least one condition must be True

# age = 20
# if age > 18 and age <=10:
#     print("You are an young adult")
# else:
#     print(" You are not adult")

# day = "saturday"
# if day == "Saturday" or day == "sunday":
#     print("it's a weekend!")
# else:
#     print("i am else")

# Real-World example ****

# Q1) Check if a username and password are correct to allow access
# username = "abc"
# password = "12345"
# user = str(input("Enter username: "))
# pas = str(input("Enter password: "))
# if user == username and pas == password:
#     print("Access Allowed")
# else:
#     print("Access Denined")

# Q2) Display actions based on the traffic light color
# light = str(input("Enter traffic light color (red, yellow, green): ")).lower()

# if light == "red":
#     print("Stop!!!!!!")
# elif light == "yellow":
#     print("Wait and Go ....")
# elif light == "green":
#      print("Gooo.....")
# else:
#    print("Please enter a valid color!!....")

# Q3) ATM machine
# withdraw = int(input("Enter the amount: "))
# amount = 1000
# balance = amount - withdraw
# if withdraw % 100 != 0:
#     print("Please enter amount in multiple of 100")
# elif withdraw > amount:
#     print("Insufficient balance")
# else:
#     print("Remaining balance is: ",balance)

# Q4) Only age is more than 18 and id = True people are enter in election room
# per = int(input("Enter your age: "))
# id = True
# if per > 18:
#     print("You can enter the vote room")
#     if id:
#         print("You are eligible to vote")
#     else:
#         print("you need ID to enter vote room")
# else:
#     print("You are young to vote!!!!!...")


# Q5) Apply discount based on total amount
# Rules ->
# >= 5000 -> 20% discount
# >= 3000 -> 10% discount
# else -> No discount

# amount = int(input("Enter the prize of the item: "))
# new_amount = 0
# if amount >= 5000:
#     new_amount = amount - (amount * 0.2 )
#     print("Therefore after discount of: 20% your new amount is: ",new_amount)
# elif amount >= 3000:
#     new_amount = amount - (amount * 0.1 )
#     print("Therefore after discount of: 10% your new amount is: ",new_amount)
# else:
#     new_amount = amount
#     print("Therefore there won't be any discount!")


# Q6) Determine if a person donate blood based on their age and weight (above 50 kg)
# age = int(input("Enter your age: "))
# weight = int(input("Enter your weight: "))
# if age >= 20 and age <=65:
#     if weight > 50:
#         print("You can donate blood")
#     else:
#         print("Underweight!, not able to donate blood")
# else:
#     print("Not fit in age limit")

# Q7) Apply for loan
age = int(input("Enter your age: "))
salary = int(input("Enter your salary: "))
civil_score = int(input("ENter your civil score: "))
if age > 18:
    if salary > 30000:
        if civil_score > 720:
            print("You can apply to loan")
        else:
            print("civil score is under 720")
    else:
        print("Salary must be minimum 30000")
else:
    print("Under age")