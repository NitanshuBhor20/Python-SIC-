
# # 1. password strength checker ->

# password = input("Enter password: ")
# if len(password) >= 8 and any(c.isupper() and c.isdigit() for c in password):
#     print("Strong password")
# else:
#     print("Weak password")

# # 2. Contact Search in Phone Book (Dictionary) ->

# phone_book = {"john": "4567891505",
#               "Maichel": "9851364759",
#               "shawn": "7853165836",
#               "Buddy": "1234569853",
#               "jasen": "7566874230"
#               }

# name = input("Enter your name: ")
# if name in phone_book:
#     print("Contact found", phone_book[name])

# else:
#     print("Contact not found")

# # *IMP 3. fiizbuz problem  ->

# def fiizbuz(n):
#     result = []
#     for i in range(1, n + 1):
#         if i % 3 == 0 and i % 5 == 0:
#             result.append("FizzBuzz")
#         elif i % 3 == 0:
#             result.append("Fizz")
#         else:
#             result.append(str(i))
#     return result
# print(fiizbuz(6))
# print(fiizbuz(15))


# # 4. Shallow - Copy list program  ->

# # changes made on copy list will directly affect on original list.
# # means changes done on copy list will also change on original list also.

# import copy

# original = [[1, 2, 3], [4, 5, 6]]
# shallow = copy.copy(original)

# shallow[0][0] = 99

# print(original)     # [[99, 2, 3], [4, 5, 6]]
# print(shallow)      # [[99, 2, 3], [4, 5, 6]]


# 5. Deep - Copy list program  ->

# # changes made on copy list will not affect on original list.
# # means changes done on deep   copy list will also change on original list also.

import copy

original = [[1, 2, 3], [4, 5, 6]]
deep = copy.deepcopy(original)

deep[0][0] = 99

print(original)     # [[1, 2, 3], [4, 5, 6]]
print(deep)      # [[99, 2, 3], [4, 5, 6]]
