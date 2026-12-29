tuple
# Tuple: ordered, immutable, allows duplicates

Data = (454,22,22, 23,454,5656,767, "string", "ravi", "sam", "john", True, False)  
#print(Data)
print(Data[8], "second element of tuple")
print(type(Data), "type of tuple")

# Data[8] = "new value" 
# print(Data)

mixed_data = [("name",
 [
    {"f_name": "ravi", "lname": "kumar"}, 
    {"f_name": "sam", "lname": "john"}
 ]
 )]
print(mixed_data, "mixed data")

print(Data.count(22), "count of 22 in tuple")
print(Data.index("ravi"), "index of 22 in tuple")

# "name", List of elements
print(type(mixed_data), "type of mixed data")



print(mixed_data, "just printing the data nothing else")
print(type(mixed_data), "type of mixed data before loops")
for outer in mixed_data:
    print(outer, "mixed data elements")
    print(type(outer), "want to know i")
    print(outer[1][0]["f_name"], "mixed data elements first element")
    if outer.__class__ == tuple:
        for inner in outer:
            print(inner, "inner elements.........")
            print(type(inner), "want to know inner type")
            print(inner[0], "try to print something inside inner loop")
            print(inner[0])
            # print(type(inner_dict, "type of inner dict"))

            # print(inner_dict.get("f_name"), "inner dict elements first element")
                    # var2 = var[0]
                    # print(var2, "inner elements second element first element")
    else:
        print("outer is not a dict")
        # else:
        #     print("outer is not a dict")
            # dict_elements = inner[1]
            # print(dict_elements, "inner elements second element")
            # print(type(dict_elements), "want to know inner type second element")
            # # var2 = var[0]
            # # print(var2, "inner elements second element first element")


        # print(inner, "inner elements.........")
        # print(inner[0], "try to print something inside inner loop")
        # print(inner, "inner elements")
        # print(type(inner), "want to know inner type")
        # dict_elements = inner[1]
        # print(dict_elements, "inner elements second element")
        # print(type(dict_elements), "want to know inner type second element")
        # # var2 = var[0]
        # # print(var2, "inner elements second element first element")
