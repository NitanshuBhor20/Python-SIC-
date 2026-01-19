# p=("nikhil",10.5,10,True)
# print(p)

# Nested Tuple
# nested_tuple = ((1,2,3), (4,5,6))
# print(nested_tuple)

# Tuple with list (List inside tuple)
# list_tuple = (1,2, [3,4,5])
# print(list_tuple)

#Typecasting of tuple to list
# a=(1,2,3,4)
# b=list(a)
# print(type(b))
# print(b)

# 1 create empty tuple
# a=()

# 2 Access value in tuple using indexing
a=(1,2,3,4,5)
print(a[2])

# 3 check existance of an item in a python tuple using if else 
a=(1,2,3,4,5)
n=1
if( n in a):
    print(n," is present in tuple")
else:
    print(n," is not present in tuple")

# 4 Fetch the specific element using indexing
a = (1,2,3,4,5,6,7,8,9)
print(a[5])


# 5 Negative indexing in tuple
a = (1,2,3,4,5,6,7,8,9)
print(a[-1])

# 6 Slicing in tuple
a = (1,2,3,4,5,6,7,8,9)
print(a[1:5])

# 7 can we update the tuple value?
# No, a tuple's values cannot be updated directly because tuples are immutable. 
# Once a tuple is created, you cannot change, add, or remove items in the original object. 
# However, you can "update" a tuple indirectly by creating a new tuple with the desired modifications. 