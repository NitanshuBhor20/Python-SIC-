# Threading is a way to run multiple operations concurrently in the same program
# Single tread (main thread by deafault execute to program).


# Thread is a smallest unit of execution with in a process. 
# A process can have multiple threads.
# All threads share same memory and same data. 
# Each thread has own execution path.
# Threading allow multiple task to run within in a single program.
# Threading in Python allows execute a multiple task at the same time using a thread.

# Why do you need threading ?

    # Improving applications responses.
    # perform multiple task at the same time
    # Reduce the waiting time.
    # Perform background processing.

# Types of threading in python:-

    # 1.Single Thread.
    # 2.Multiple Threads.

# Without Threading :-


# def nik():
#     for i in range(3):
#         print("nikhil")

# def ava():
#     for i in range(3):
#         print("avanti")

# nik()
# ava()

# Using Threading :-

# import threading
# import time

# def print_numbers():
#     for i in range(1,6):
#         print("Numbers:",i)
#         time.sleep(1)                   # time.sleep() is used for sleep of time between two different threads

# def print_letters():
#     for ch in ["A","B","C","D","E"]:
#         print("Letter:",ch)
#         time.sleep(1)                    # time.sleep() is used for sleep of time between two different threads

# t1 = threading.Thread(target=print_numbers)
# t2 = threading.Thread(target=print_letters)

# # Start threads
# t1.start()
# t2.start()

# # Wait for both threads to complete
# t1.join()
# t2.join()


#Ex2 :----    Add,Sub,Mul,Div

# import threading
# import time

# def print_add():
#     print("Add1 ",2+3)
#     print("Add2 ",3+3)
#     print("Add3 ",5+3)
#     print("Add4 ",9+3)
#     time.sleep(1)

# def print_sub():
#     print("Sub1 ",2-3)
#     print("Sub2 ",3-3)
#     print("Sub3 ",5-3)
#     print("Sub4 ",9-3)
#     time.sleep(1)

# def print_mul():
#     print("Mul1 ",2*3)
#     print("Mul2 ",3*3)
#     print("Mul3 ",5*3)
#     print("Mul4 ",9*3)
#     time.sleep(1)

# def print_div():
#     print("Div1 ",2/3)
#     print("Div2 ",3/3)
#     print("Div3 ",5/3)
#     print("Div4 ",9/3)
#     time.sleep(1)

# t1 = threading.Thread(target=print_add)
# t2 = threading.Thread(target=print_sub)
# t3 = threading.Thread(target=print_mul)
# t4 = threading.Thread(target=print_div)

# # Start threads
# t1.start()
# t2.start()
# t3.start()
# t4.start()

# # Wait for both threads to complete
# t1.join()
# t2.join()
# t3.join()
# t4.join()


# Ex3 :---  Even-Odd

# import threading
# import time

# def even():
#     for i in range(1,15):
#         if i % 2 == 0:
#             print("Even: ",i)
#             time.sleep(1)

# def odd():
#     for i in range(1,15):
#         if i % 2 != 0:
#             print("Odd: ",i)
#             time.sleep(2)

# t1 = threading.Thread(target=even)
# t2 = threading.Thread(target=odd)

# t1.start()
# t2.start()

# t1.join()
# t2.join()


# Ex3 :----- Positive,Negative,Zero

import threading
import time

def positive():
    for i in range(1,15):
        if i > 0:
            print("Positive: ", i)
            time.sleep(1)

def negative():
    for i in range(15,-15):
        if i < 0:
            print("Negative: ", i)
            time.sleep(1)

def zero():
    for i in range(-15,15):
        if i == 0:
            print("Zero: ", i)
            time.sleep(1)

t1 = threading.Thread(target=positive)
t2 = threading.Thread(target=negative)
t3 = threading.Thread(target=zero)

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

