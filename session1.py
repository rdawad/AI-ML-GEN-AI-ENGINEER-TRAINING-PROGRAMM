# python data strcuture 
list
set
dict
tuple   

# List: ordered, mutable, allows duplicates
# Set: unordered, mutable, no duplicates
# Dict: ordered, mutable, no duplicate keys
# Tuple: ordered, immutable, allows duplicates

# in, not in, is, is not, ==, !=, <, >, <=, >=

# List: [], list(), [1, 2, 3], ['a', 'b', 'c']
# Set: set(), {1, 2, 3}, {'a', 'b', 'c'}
# Dict: {}, dict(), {'key1': 'value1', 'key2': 'value2'}, {'a': 1, 'b': 2}
# Tuple: (), tuple(), (1, 2, 3), ('a', 'b', 'c')


students_data = [0,1, 2, 3, 4, 5,5, 6, 6.6334, 456464, "string", "ravi", "sam", "john", True, False]  # list , python list 
print(students_data, "before adding the data")  # Output: [1, 2, 3, 4, 5, 6, 6.6334, 456464, 'string', 'ravi', 'sam', 'john', True, False]
#students_data.append([333,444,555])  # append multiple values to the list
print(students_data, "after adding data")  # Output: [1, 2, 3, 4, 5, 6, 6.6334, 456464, 'string', 'ravi', 'sam', 'john', True, False, 'appending some strings']


# # for append situation 
# students_data.append([333,444,555]) # worlks 
# students_data.append(444) # working
# students_data.append("ravi") # working 
# students_data.append(333,444,555) doesnt work, list argument expect 1 values given 6


students_data.extend("somestringextending")  # extend multiple values to the list
print(students_data, "after extending data") 
#[0, 1, 2, 3, 4, 5, 5, 6, 6.6334, 456464, 'string', 'ravi', 'sam', 'john', True, False, "somestringextending"]
# students_data.extend([333,444,555]) # work
# students_data.extend(444) # didnt work

# students_data.extend(333,444,555) didnt work



# #data types
# 12344 type(int)
# 1231.43342 type(float)
# "somestrigng" type(str)
# "write somrting" type(str)
# True type(bool)
# False type(bool)


# print(students_data)  # Output: 1
# students_data_set = {1, 2, 3, 4, 5, 7,6,9,0, 8, 1, 2, 3}
# print(students_data_set)  # Output: {1, 2, 3, 4, 5}
# students_data_dict = {'student1': 1, 'student2': 2, 'student3': 3, "student1": 4}
# print(students_data_dict)  # Output: {'student1': 4, 'student2': 2, 'student3': 3}
# students_data_tuple = (1, 2, 3, 4, 5, 5, 3)
# print(students_data_tuple)  # Output: (1, 2, 3, 4, 5)
# students_data.append(7)
# print(students_data)  # Output: [1, 2, 3, 4, 5, 6, 7]

# # if else elif finally 
# # for while break continue pass

# if type(students_data) == list:
#     print("students_data is a list")
# else:
#     print("students_data is not a list")
# # finally:
# #     print("This is the end of the if-else block")

# def check_data_type(data):
#     if isinstance(data, list):
#         while True:
#             do_something = input("Do you want to continue? (yes/no): ")
#             if do_something.lower() == "yes":
#                 print("Continuing...")
#                 break
#         print("students_data is a list...")
#         return "list"
#     elif isinstance(data, set):
#         return "set"
#     elif isinstance(data, dict):
#         return "dict"
#     elif isinstance(data, tuple):
#         return "tuple"
#     else:
#         return "unknown"

# # to_pass_another_function = check_data_type(students_data)  # Output: list
# # print(to_pass_another_function)  # Output: list

# import pandas as pd


# data = pd.DataFrame(students_data, columns=['Students'])
# print(data)  # Output: DataFrame with students_data

# dataframe = pd.DataFrame(    {
#         "Name": [
#             "Braund, Mr. Owen Harris",
#             "Allen, Mr. William Henry",
#             "Bonnell, Miss Elizabeth",
#         ],
#         "Age": [22, 35, 58],
#         "Sex": ["male", "male", "female"],
#     })
# #print(dataframe)  # Output: DataFrame with the provided data

# print(dataframe["Age"])  # Output: Series with the 'Age' column values



# df = pd.read_csv(r"C:\Users\RaviDawade\Downloads\course_week0_week1\course\data\claims.csv")
# print(df)  # Output: DataFrame with the CSV data

# df.info()  # Output: Information about the DataFrame, including column names, data types, and non-null counts

# import matplotlib.pyplot as plt


