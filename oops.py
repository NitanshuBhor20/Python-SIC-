# OOPS is a programming approach where we oraganise code using class and objects just like real world entity.
# Ex. class -> Car
#     object -> BMW, Audi, etc.


# Why is OOPS important ->

# 1. Write clean and structure Code
# 2. Reuse code no repetition
# 3. Make code easy to understand


# key concepts of OOPS ->

# 1. Class          ->  Blueprint of objects
# 2. Object         ->  Instance of a class
# 3. Constructor    ->  Use to initialize the objects
# 4. Encapsulation  ->  Data hiding
# 5. Inheritance    ->  Reusing code
# 6. Polymorphism   ->  Many forms
# 7. Abstraction    ->  Hiding internal details






#                                   ###########  Inheritance  ###########




# Inheritance is one of the core concepts of Object-Oreiented Programming. 
# It allows a class (child class) to inherit properties. 
# Methods from another class (parent class).

# why we use inheritance ? ->

# 1. Code reusability
# 2. Structure and hierarchy
# 3. Extending functionality without modifying the base class

# # Syntax in python :-
# class parent:
#     # parent class
#     pass

# class child(parent):
#     # child class inherits from parent
#     pass


# self -> It is refer to the current instance

# 1) Single Level Inheritance :-

# # Ex1:
# class father():
#     def king(self):
#         print("I am king of my family")

# class son(father):
#     def ni(self):
#         print("Hi i am son")

# d = son()
# d.ni()
# d.king()

# # Ex2:
# class fruits():
#     def name(self):
#         print("I am Apple")

# class fruit_col(fruits):
#     def color(self):
#         print("My color is red")

# f = fruit_col()
# f.color()
# f.name()

# 2) Multilevel Inheritance :-

# A class is derived from another derived class.

# # Ex1:
# class grandfather():
#     def abc(self):
#         print(" I am grandfather")

# class father(grandfather):
#     def xyz(self):
#         print(" I am father")

# class son(father):
#     def pqr(self):
#         print(" I am son")

# s = son()
# s.abc()
# s.xyz()
# s.pqr()

# # Ex2 :
# class A():
#     def a(self):
#         print("Hello")

# class B(A):
#     def b(self):
#         print("hi")

# class C(B):
#     def c(self):
#         print("Hii.......")

# cl = C()
# cl.a()
# cl.b()
# cl.c()

# 3) Multiple Inheritance :-

# A child class inherits from more than one parent class.

# # Ex1:
# class father:
#     def skills(self):
#         print("Father ka paise ")

# class mother:
#     def skills(self):
#         print("Mother ka paise")

# class child(father):
#     def abc(self):
#         print("v i am child paisa nhe hai")

# obj = child()
# obj.abc()
# obj.skills()

# # Ex2:
# class cars:
#     def skills(self):
#         print("Cars...")

# class brand:
#     def skills(self):
#         print("BMW , Audi")

# class child(cars):
#     def abc(self):
#         print("BMW X5....")

# obj = child()
# obj.abc()
# obj.skills()

# 4) Hierarchical inheritance :-

# Multiple child classes inherits from the same parent class.

# class father():
#     def abc(self):
#         print("i am father")
    
# class son1(father):
#     def rahul(self):
#         print("i am rahul")

# class son2(father):
#     def prathmesh(self):
#         print("i am prathmensh")
        
# class son3(father):
#     def sonal(self):
#         print("i am sonal")

# a = son3()
# a.sonal()
# a.abc()

# 5) hybrid inheritance :-

# class A:
#     def abc(self):
#         print("class A")

# class B:
#     def pqr(self):
#         print("Class B")

# class C(A):
#     def xyz(self):
#         print("Class C")

# class D(C, B):
#     def efg(self):
#         print("Class D")

# obj = D()
# obj.abc()
# obj.pqr()
# obj.xyz()
# obj.efg()





#                                   #*#*#*#*#*#  Polymorphism  #*#*#*#*#*#




# Polymorphism means "many forms".
# In Object-Oriented Programming, polymorphism allows methods with the same name to behave differently depending on the 
# object calling the 

# Method overloading ->

# By navtive python does not support method overloading.
# but it always take closest or nearest function to call when two function have same name.

# #Ex1:
# class test:
#     def show(self, a):
#         print(a)

#     def show(self, a, b):
#         print(a, b)

# t = test()
# t.show(10,54)

# # Ex2:
# class test1:
#     def show(self, a):
#         print(a)

#     def show(self, a, b):
#         print(a + b)

# t = test1()
# t.show(10,54)

 
#   Method overriding ==>

# Runtime Polymorphism (Method Overriding)
# Supported in Python
# Achieved through inheritance
# A child class can override the method of the parent class.

#     Why Method overriding ==>

# 1. To change the behaviour of parent class method.
# 2. To achive run-time polymorphism.
# 3. To provide spwecific implementation in child class.

#     basic rules of method overrriding ->

# 1. Method name must be same.
# 2. Parameter must be same.
# 3. Inheritance must be persent.
# 4. Child method has a priority.


# # Ex1:
# class A:
#     def nikhil(self):
#         print("hi i am parent class nikhil")

# class B(A):
#     def nikhil(self):
#         print("hi i am child class nikhil")

# obj = B()
# obj.nikhil() 

# # Ex2:
# class Bank:
#     def interest(self):
#         print("Bank interest is 4%")

# class SBI(Bank):
#     def interest(self):
#         print("SBI interest is 6%")

# class HDFC(Bank):
#     def interest(self):
#         print("HDFC interest is 9%")

# b1 = SBI()
# b2 = HDFC()
# b1.interest()
# b2.interest()

#     'Super' keyword in Python ->

# 'super' is build-in function in python 
# Calls methods and constructor of the parent class from inside child class.

#      Why use 'super' ->

# 1. Reuse parent class code.
# 2. Avoid code duplication.
# 3. To call parent constructor.
# 4. Support multiple inheritence.
# 5. To access overriden methods.

# # Example :-
# class parent:
#     def display(self):
#         print("Parent display method")

# class child(parent):
#     def display(self):
#         super().display()
#         print("Child display method")

# obj = child()
# obj.display()

# # Constructor Overriding ==>
 
# # Ex1 :-
# class parent:
#     def __init__(self):
#         print("Parent Constructor")

# class child(parent):
#     def __init__(self):
#         super().__init__()
#         print("Child constructor")

# c = child()

# # Ex2 :-
# class parent:
#     def __init__(self):
#         print("Parent Constructor")
    
#     def display(self):
#         print("Parent classs display method")

# class child(parent):
#     def __init__(self):
#         super().__init__()
#         print("Child constructor")
    
#     def disp(self):
#         print("Child classs display method")

# c = child()
# c.display()
# c.disp()





#                                   #*#******#*#  Abstraction  #*#*****#*#




# Abstraction means hiding the internal implementation and showing only essential features to the user.

# It helps in ->

# 1. Reducing complexity
# 2. Increasing security
# 3. Improving modularity

# How to implement abstraction in python ? ->

# you must:
# Import ABC and abstractmethod from abc module

#Ex1 :-
## created code of addition and subtraction in another file named 'first.py' and imported the functions in this file.

# import abstraction 

# abstraction.add()
# abstraction.sub()
