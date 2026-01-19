# In python,  a string is an immuatble sequence of characters used
# Strings are defined by enclosing characters in single ('..'), double ("...") or triple quotes ("'...'").
# Immutable -> once created , strings cannot be modified
# Indexed -> Supports indexing and slicing
# Iterables -> can be looped through.

#  # single Quotes
# str = 'Hello'

# # Accessing Chacters
# text = "Python"
# print(text[0])
# print(text[-3])

# # String Slicing
# text = "Python"
# print(text[0:3])
# print(text[:3])
# print(text[3:])

# Method ->

# # 1) startswith() and endswith()
# text = "Python Programming"
# print(text.startswith("Py"))  #True
# print(text.endswith("ing"))  #True

# # 2) isalpha(), isdigit(), isalnum()
# print("abc".isalpha())     #True
# print("123".isdigit())     #True
# print("abc123".isalnum())  #True

# # 3) Converting to string
# num = 123
# str_num = str(num)
# print(str_num, type(str_num))

# # 4) Check for substring
# sentence = "Learning Python is fun"
# print("Python" in sentence)  #True
# print("Java" not in sentence)

# # 5) Immutable Nature of strings
# text = "hello"
# text[0] = 'y'
# print(text)

# # 6) len
# a = 'python'
# print(len(a))

# # 7) Uppercase
# a = 'python'
# print(a.upper())

# # 8) Lower
# a = 'PYTHON'
# print(a.lower())

# # 9) Replace
# a = 'python'
# print(a.replace('p','k'))
# print(a.replace('t', 'o'))
# print(a)

# # 10) Count
# a = 'pppppython'
# print(a.count('n'))

# 11) split
# txt = "welcome to the jungle"
# x = txt.split()
# print(x)
# #           OR
# data = "apple,banana,cherry,orange"
# fruits = data.split(",")
# print(fruits)

print("Python"[::-1])
print(type(None)) 