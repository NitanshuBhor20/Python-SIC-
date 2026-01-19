# *IMP Define Empty SET
# a = set()
# print(type(a))

# Add
# a = {10, 20}
# a.add(30)
# print(a)

# Update
# a ={10, 20, 30}
# a.discard(20)
# a.add(35)
# print(a)

# *IMP Remove (Show error if the condition is false (value or index is not present))
# a = {1 , 2 , 3 }
# a.remove(2)
# print(a)

# clear
# a = {1, 2, 3}
# a.clear()
# print(a)

# POP (Remove random element from set) -> Reason (It is unordered collection)
# a = {1 , 2 , 3 , 4 , 5}
# a.pop()
# print(a)

# Union (It combine both value and return only unique value duplicate value will count only one time)
# s1 = {1,2,3,4,5}
# s2 = {4,5,6,7,8}
# print(s1.union(s2))

# Intersection (Combine the common value in two sets and return a new value which is common in both sets)
# s1 = {1,2,3,4,5}
# s2 = {4,5,6,7,8}
# print(s1.intersection(s2))

# *IMP Discard (Does not show error even if the condition is false (value or index is not present)and shows the remiaining)
# a = {1,2,3,4,5}
# a.remove(2)
# a.discard(8)
# a.discard(4)
# print(a)

# Find students not present today
# total = {"Amit" , "Rohit" , "Sneha"}
# present = {"Amit"  , "Sneha"}
# absent = total - present
# print(absent)
# print(total.difference(present))

# Find Mutual friends
# user1 = {"Rahul" , "Amit" , "Sneha"}
# user2 = {"Amit" , "Karan"}
# print(user1 & user2)
# print(user1.intersection(user2))

# Ensure username is unique
# usernames = {"Nikhil" , "Amit"}
# new_user = "Nikhil"
# # new_user = "Karan"
# if new_user in usernames:
#     print("Username already exists")
# else:
#     usernames.add(new_user)
# print(usernames)

# *IMP Swap two numbers without temp variable 
# Method 1
# a = 10
# b = 20
# a = a + b #10+20=30
# b = a - b #30-20=10
# a = a - b #30-10=20
# print(a, b)

#Method 2
# a = 10
# b = 20
# a = a*b #10*20=200
# b = a/b #200/20=10
# a = a/b #200/10=20
# print(a,b)

# Method 3
# a = 10
# b = 20
# a, b = b, a
# print(a, b)

# *IMP Remove Duplicate word from sentence 
sentence = "python is easy and python is powerful"
duplicate = sentence.split()
print(set(duplicate))
