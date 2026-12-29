# This is a simple Python script to explore
#  basic data structures like Tuples and Sets.
# Data structure 'SET' is unordered nature makes it useful for 
# storing unique items.It allows  no duplicate elements 
# and provides efficient membership testing and mutable.

#a={1, 2, 3, 4, 5,2, 3, 4, 5,[1234],{"name":"John"}}
#print(a) (TypeError: unhashable type: 'list')

a = {1, 2, 3, 4, 5, 2, 3, 4, 5}
id(a) # This will give the memory address of the set 'a'
print(a) # This will print the unique elements of the set 'a'
print(id(a)) # This will print the type of 'a', which is <class 'set'>
a.update({6, 7, 8}) # This will add the elements 6, 7, and 8 to the set 'a'