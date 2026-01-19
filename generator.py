# What is generator in Python ? ->
# A generator is special type of function that allows you to generate values one at a time, instead of returning them all at once.
# Instead of return keyword, we use the "yield" keyword.
# They are memory efficient ( don't store everything in memory, generate values on demand).

# Why use generator ?
# Saves memory -> useful for large datasets.
# Faster execution for streaming data.
# Easy to impllement iterators.

# Difference between yield and return keyword ->
# return -> exits the function and sends a value back to the caller.
# yield -> produces a value and pauses the function, maintaining its state for the next call.

# # 1. generator for squares of number.
# def squares(n):
#     for i in range(1, n+1):
#         yield i * i

# gen = squares(3)

# print(next(gen))  # Output: 1
# print(next(gen))  # Output: 4
# print(next(gen))  # Output: 9
# # print(next(gen))  # Raises StopIteration

# # 2. Addition of two numbers using generator.
# def add(a, b):
#     yield a + b

# gen = add(2, 3)
# gen1 = add(10, 15)
# print(next(gen))  # Output: 5
# print(next(gen1))  # Output: 25

# # 3. Cube of numbers using generator.
# def cubes(n):
#     for i in range(1, n+1):
#         yield i * i * i

# gen = cubes(5)
# print(next(gen))  # Output: 1
# print(next(gen))  # Output: 8 
# print(next(gen))  # Output: 27
# print(next(gen))  # Output: 64
# print(next(gen))  # Output: 125
# # print(next(gen))  # Raises StopIteration
