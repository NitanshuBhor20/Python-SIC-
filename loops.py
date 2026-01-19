# A for loop in python is used for iterating over sequence like lists, tuples, dictionary, String


# # for varibale in iterable:
# fruits = ["apple", "banana", "cherry"]
# for i in fruits:
#     print(i)

# # You can iterate over each character in a string
# word ="hello" 
# for char in  word:
#     print(char)

# # Iterating Through a list to modify each element
# my_list = [1,2,3,4,5]
# for i in range(len(my_list)):
#     my_list[i] = my_list[i] * 2
# print(my_list)


# # Iterating Through a list of numbers and printing their squares
# num = [1,2,3,4,5]
# for n in num:
#     print(n * n)

# # Loop Through a list and check for a specific Item
# fruits = ["apple", "banana", "cherry", "orange"]
# item_to_find = "banana"

# for fruit in fruits:
#     if fruit == item_to_find:
#         print(fruit,"Item found")
#         break
# else:
#     print(f"{item_to_find} not found!")

# Using Break , Continue , pass
# break -> Exits the loop prematurely.
# continue -> Skips the current iteration.
# pass -> Executes after loop completion (if not exited by break).

# # Sum of list
# list = [1,2,3,4,5]
# sum = 0
# for i in range(1, 6):
#     sum = sum + i
# print(sum) 

# # Cube of list and storing it in another list
# list1 = [1,2,3,4,5]
# list2 = []
# for i in range(1,6):
#     cube = i * i * i
#     list2.append(cube)
# print("Original list: ",list1)
# print("Cubed list: ",list2)

# # ** Very IMP Flattening a list of lists ( Combining all sub list inside main list and display in one list)
# lists = [[1,2,3], [4,5], [6,7]]
# flattened = []
# for sublist in lists:
#     for item in sublist:
#         flattened.append(item)
# print(flattened)

# # Find the second highest number in list
# list = [10,35,45,25,65,62,30,52]
# high = 0
# for i in list:
#     if i > high:
#         high = i
# list.remove(high)
# ans = 0
# for i in list:
#     if i > ans:
#         ans = i
# print(ans)




# While Loop :-------

# Python While Loop is used to execute a block of statements repeatedly until a given condition is satisfied. 
# When the condition becomes false, the line immediately after the loop in the program is executed.

# Ex:---

# count = 0
# while count < 3:
#     count = count + 1
#     print("Hello")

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
