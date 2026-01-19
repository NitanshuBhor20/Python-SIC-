
# What is DSA ? 

# Data Structure -> A way to store and organize data.
# Example: List, Stack, Queue.

# Algorithm -> A Step-By-Step procedure to solve a problem.
# Example: Searching for a number in a list, sorting numbers.

# DSA = Data Structures + Algorithms.

# Arrays / Lists

# Array = Collection of elements in continuous memory.
# In python, we use lists instead of arrays.
# Example: 


# # Stack 

# class stack:
#     def __init__(self):
#         self.value = []
#     def push(self,x):
#         self.value = [x] + self.value
#     def pop(self):
#         return self.value.pop(0)
# s = stack()
# s.push(10)
# s.push(20)
# s.push(30)
# s.push(50)
# print(s.value)
# s.pop()
# print(s.value)


# Queue (FIFO - First In First Out)
# First item added -> first one removed.
# using list of queue

# Ex :-
# class queue:
#     def __init__(self):
#         self.value = []
#     def en(self, x):
#         self.value.append(x)
#     def deque(self):
#         front = self.value[0]
#         self.value = self.value[1:]
#         return front
     
# q = queue()
# q.en(1)
# q.en(2)
# q.en(3)
# q.en(5)
# print(q.value)
# q.deque()
# print(q.value)


#                                      ########****######  Searching  ########****######



# Linear Search  -> Check one by one.
# Binary Search  -> Check middle (works on sorted list).



# 1) Linear Search :-------

# Example (Linear Search):

# arr = [5, 8, 2, 9, 1]
# target = 9

# for i in arr:
#     if i == target:
#         print(f"Found: {i}")
#         break

# Linear Search using function :--
# def linear(n):
#     arr = [5, 8, 2, 9, 1]
#     target = n
#     for i in arr:
#         if i == target:
#             print("Found: ",i)
#             break
# linear(9)

# Linear Search using Dictionary :--

# dict = {5:"abc", 8:"pqr", 2:"xyz", 9:"efg", 1:"def"}
# target = 9

# for i in dict:
#     if i == target:
#         print(f"Found: {i} : {dict[i]}")
#         break



# 2) Binary Search :----

# def binary(arr,target):  #[10,20,30,40,50]
#     left,right = 0, len(arr)-1
#     while left < right:
#         mid = (left + right) // 2
#         if arr[mid] == target:
#             return mid
#         elif arr[mid] < target:
#             left = mid + 1
#         else:
#             right = mid + 1
#     return -1
# arr = [10, 20, 30, 40, 50]
# target = 40
# print(binary(arr, target))

