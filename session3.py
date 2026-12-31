#Tuple: ordered, immutable, allows duplicates

Data = (22, 22, 23, 21, 454, 454, 5656, 767, "string", "ravi", "sam", "John", True, False)
print(Data)
print(Data[0], "First element of tuple")
print(type(Data), "Type of tuple")

#Data[8] = "new value"
#print(Data)

mixed_data = [("name", 
[
    {"f_name": "ravi", "lname": "kumar"}, 
    {"f_name": "sam", "lname": "john"}
]
)]
print(mixed_data, "mixed_data")
print(type(mixed_data), "Type of mixed data")




#print(Data.count(22))
#print(Data.index(22))

for i in mixed_data:
    print(i, "mixed data elements")
    print(type(i), "want to know i")
    for j in i:
        print(j)
        print(type(j))
        #print(j[0].get("f_name"))
        