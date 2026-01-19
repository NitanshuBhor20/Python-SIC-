
# What is File Handling?

# File handling is used to store data peramently.
# File handling in a python allows you to read, write, append, and modify file stored on your system.
# Python provides built-in functions and a powerful with statement to manage file operations safely and efficiently.

#      |----------|---------------------------------|
#      |   Mode   |           Description           |
#      |----------|---------------------------------|
#  1.  |  `'r'`   | Read (default)                  |
#  2.  |  `'w'`   | Write (overwrites file)         |
#  3.  |  `'a'`   | Append (adds to end)            |
#  4.  |          |                                 |
#  5.  |          |                                 |
#  6.  |          |                                 |
#      |----------|---------------------------------|


#### Pending !!!! Pending !!!!!!
# r+ and w+ tomorrow task  with proper explaination and 2 example each


# write  -> It overwrite the existing content of file
# append  -> It adds the content at the end of file.


# # 1. Writing to a file (Overwrites existing) :-

# with open("file12344.txt", "w") as f:
#     f.write("PCU college  ")


# # 2. Read to a file :-

# with open("file12344.txt", "r") as f:
#     content = f.read()
#     print(content)


# # 3. Append to a file (End of file) :-

# with open("file12344.txt", "a") as f:
#     f.write("PCU, PUNE, INDIA, USA, UK")


# # 4. Reading Line-By-Line

# with open("file12344.txt", "r") as f:
#     for line in f:
#         print(line)
#         print(line.strip())           # .strip() removes newline


# # 5. File Existence & Deletion (using os)

# import os

# if os.path.exists("file12.txt"):
#     os.remove("file12.txt")
#     print("File deleted... ")
# else:
#     print("File does not exist.... ")


# # 6. Count the words in a file

# with open("file12344.txt", "r") as f:
#     content = f.read()
#     words = content.split()
#     print("Total words: ",len(words))

# r+ -> read + write
# opens an existing file only
# does not delete existing content
# allows both reading and writing

# If file does not exist it will show file not found error

with open("file12344.txt", "r+") as f:
    print(f.read())

    f.seek(0)
    f.write("Hello python")
    f.write("\n Welcome...")
    print(f.read())

