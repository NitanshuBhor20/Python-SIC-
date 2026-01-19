# *) What is Pandas ?
# ---->  A Pandas is open source python library used for data analysis , data manuplation , data cleaning, handling the structure data.

# *) Why Pandas is nedded ?
# ----->
# 1. Python alone is not efficient for large dataset.
# 2. Pandas helps to read large dataset easily.
# 3. Clean missing or incorrect data.
# 4. Analys data quickly. 
# 5. Handle real world data.

# *)Features of Pandas :-----

# 1. Fast and efficient.
# 2. Easy data handling.
# 3. Powerful data analysis tools.
# 4. Support multiple file format.
# 5. Handling missing data.

# Pandas Datastructure :------

# Pandas mainly used 2 datastructure
# 1. Series
# 2. DataFrame

# 1. Series -> It is one dimenstional array.(Rows)
# 2. DataFrame  -> It is Two dimenstional array ( Row + Columns)


# ***Series Ex :-----

# import pandas as p

# s = p.Series([10, 20, 30, 40])
# print(s)



# ***DataFrame Ex :--------

# import pandas as pd

# data = {
#     "Name":["Amit", "Neha", "Rahul"],
#     "Age": [20, 21, 22],
#     "Marks": [85, 56, 89]
# }

# df = pd.DataFrame(data)
# print(df)

# From Dictionary
# pd.DataFrame({"A":[1,2], "B":[3,4]})

# From List
# pd.DataFrame([[1,2],[3,4]], columns=["A","B"])



# # 1) Mean 
# import pandas as pd

# data = {
#     "Name": ["Amit","Neha", "Rahul"],
#     "Marks": [85, 90, 88]
# }

# df = pd.DataFrame(data)       # DataFrame() creates table
# print(df)  # case 1          
# print("Average Marks: ", df["Marks"].mean())   # case 2              # mean() gives average



# # 2) Filtering & Sorting Data :-----

# import pandas as pd

# data = {
#     "Name": ["Amit","Neha", "Rahul", "Pooja"],
#     "Marks": [85, 90, 88, 95]
# }

# df = pd.DataFrame(data)

# # Filter students with marks > 80
# high_score = df[df["Marks"] > 90 ]
# print(high_score)

# 3) Handling Missing Values (Data Cleaning)  :-------

# operations used:
# Avalilable values are shown as a False
# True-> value is missing 
# False->value is present


# 4) Filling Missing Values 
# fillna()   #fillna() is used to replace missing values (NaN / None)

# import pandas as pd

# data = {
#     "Name": ["Amit","Neha", "Rahul"],
#     "Marks": [85, None, 88]
# }
# df = pd.DataFrame(data)
# print(df)
# df["Marks"] = df["Marks"].fillna(0)
# print("\n After Cleaning: ")
# print(df)
# print("\n Average Marks: ", df["Marks"].mean())




# Operations --->>>>>

# import pandas as pd

# data = {
#      "Name": ["Amit","Neha", "Rahul", "Pooja", "Karan"],
#      "Department": ["IT","IT","CS","CS","IT"],
#       "Marks": [85, None, 88, 90, None]
# }
# df = pd.DataFrame(data)

# # 1. Original Data
# print("1. Original Data")
# print(df)

# # 2. Display first 3 rows 
# print("\n2. First 3 Records")
# print(df.head(3))

# # 3. Shape & Data Types                                    # Shape means shows ->  row, columns format
# print("\n3. Shape: ",df.shape)
# print("\nData Types: ")
# print(df.dtypes)

# # 4. Handle Missing values                                 # Missing value create issue so avoid null values
# df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
# print("\n4. After Filling Missing Marks")
# print(df)

# # 5. Result Columns Added
# def result(m):
#     return "Pass" if m >= 75 else "Fail"
# df["Result"] = df["Marks"].apply(result)
# print("\n5. Result Column Added")
# print(df)

# # 6. Filter Passes Students
# passed_students = df[df["Result"] == "Pass"]
# print("\n6. Filter Passes Student")
# print(passed_students)

# # 7. Sort by Marks (Descending)
# sorted_df = df.sort_values("Marks", ascending=False)
# print("\n7. Sort by Marks (Descending)")
# print(sorted_df)

# # 8. Average Marks
# avg_marks = df["Marks"].mean()
# print("\n8. Average Marks: ",avg_marks)

# # 9. Group by Department
# dept_avg = df.groupby("Department")["Marks"].mean()
# print("\n9. Department Wise Average Marks")
# print(dept_avg)

# # 10. Save report to CSV
# sorted_df.to_csv("student_result_report.csv", index = False)
# print("\n10. Report sav ed as student_result_report.csv")


# Problem :------- 

# Some students marks are missing perform the following
# 1. Create DataFrame 
# 2. Identify misiing value
# 3. Replace missing value is 0
# 4. Display student who score more than 70.

# import pandas as p

# data = {
#     "Name":["Nitanshu","Arpita","Shivam","Vaishnavi","Nandini","Sumit"],
#     "Marks":[85,90,None,85,64,None]
#     }
# df = p.DataFrame(data)
# print(df)
# df["Marks"]=df["Marks"].fillna(0)
# high_score = df[df["Marks"] > 70 ]
# print(high_score)


# Student result analysis
# College has students result data with missing marks
# Make Dictionary -> Name,dept,marks 
# 1. Create DatatFrame.
# 2. Fill missing mark with average mark
# 3. Add new column result pass if marks > 75 else Fail
# 4. Display only passed student
# 5. Find department wise average marks

import pandas as pd

data = {
     "Name": ["Amit","Neha", "Rahul", "Pooja", "Karan"],
     "Department": ["IT","IT","CS","CS","IT"],
      "Marks": [85, None, 88, 90, None]
}
df = pd.DataFrame(data)
print(df)
# df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
# print(df)
def result(m):
    return "Pass" if m >= 75 else "Fail"
df["Result"] = df["Marks"].apply(result)
print(df)
pass_std = df[df["Result"] == "Pass"]
print(pass_std)
dept_avg = df.groupby("Department")["Marks"].mean()
print(dept_avg)