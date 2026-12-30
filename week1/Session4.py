# Tuples: They are ordered, immutable,allows duplicate

data=(23,45,23,78,'string','naaz','TRUE','false')
#print(data,"before adding")
tuple1=(23,45,23,78,'string','naaz','TRUE','false')
#print(tuple1,"after adding")

# lets use tuples inbuilt functions
#print(data.count(23)) # This will count the occurrences of 23 in the tuple 'data'
#print(data.index('naaz')) # This will return the index of the first occurrence of 'naaz' in the tuple 'data'
#print(len(data)) # This will return the length of the tuple 'data'
#print(data[6]) # This will return the element at index 6 in the tuple 'data'
#print(type(data)) # This will return the type of 'data', which is <class 'tuple'>
# I want a variable which is an example of list not tuple, it should have mixed data types and should be mutable. Please provide an example of such a variable.
# i WANT TO CEATE A NESTED LOOP USING A MIXED DATA TYPE LIST, THE LIST SHOULD HAVE DICTIONARIES, STRINGS, AND INTEGERS. PLEASE PROVIDE AN EXAMPLE OF SUCH A LIST AND A NESTED LOOP THAT ITERATES THROUGH IT.
# Sure! Below is an example of a variable that is a list with mixed data types, including dictionaries, strings, and integers. Additionally, I will provide a nested loop that iterates through this list.
MIXED_LIST = [
    {"name": "Alice", "age": 30},
    "Hello",
    42,
    {"name": "Bob", "age": 25},
    "World",
    100
]   
#print(MIXED_LIST)
    # lets write a nested loop to iterate through the MIXED_LIST
#for item in MIXED_LIST: # why item is "hello" not the dictionary {"name": "Alice", "age": 30}?
    #print(f"Item: {item}")
   # print(type(item))
   # for inner_item in item :
      #  print(f"Inner Item: {inner_item}")

# Using Isinstance to check the type of each item in the MIXED_LIST and handle them accordingly
for item in MIXED_LIST:
    print(f"Item: {item}")
    if isinstance(item, dict):
        for key, value in item.items():
            print(f"Inner Item: {key} = {value}")

# item.__class__ is an attribute that holds the value's type, so no function call is needed.
#Looping over a dictionary gives its keys, and item[key] gets each value.
for item in MIXED_LIST:
    print(f"Item: {item}")
    if item.__class__ == dict:      # replaces isinstance()
        for key in item:            # replaces .items()
            print(f"Inner Item: {key} = {item[key]}")

# If I want to use  . get method to access the values in the dictionary, I can modify the nested loop as follows:
for item in MIXED_LIST:
    print(f"Item: {item}")
    if item.__class__ == dict:
        for key in item:
            print(f"Inner Item: {key} = {item.get(key)}")   # instead of item[key]
        

