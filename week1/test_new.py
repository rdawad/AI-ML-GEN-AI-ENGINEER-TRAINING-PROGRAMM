students_data = [1, 2, 3, 4, 5]
print(students_data)  # Output: [1, 2, 3, 4, 5]

students_data_set = {1, 2, 3, 4, 5, 7, 6, 9, 0, 8, 1, 2, 3}
print(students_data_set)  # Output: {0, 1, 2, 3, 4, 5, 6, 7, 8, 9}

students_data_dict = {'student1': 1, 'student2': 2, 'student3': 3, "student1": 4}
print(students_data_dict)  # Output: {'student1': 4, 'student2': 2, 'student3': 3}

students_data_tuple = (1, 2, 3, 4, 5, 5, 3)
print(students_data_tuple)  # Output: (1, 2, 3, 4, 5, 5, 3)

try:
    if type(students_data) == list:
        print("students_data is a list")
    else:
        print("students_data is not a list")
finally:
    print("This is the end of the if-else block")