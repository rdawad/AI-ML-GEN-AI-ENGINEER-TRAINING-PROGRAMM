#tuple and  #set

#What is tuple?

#What is set?
#set
#un ordered mutable no duplicate

#creating set
a={1,2,3,4,5,6,7,8,9,9,1}
print(a) #{1, 2, 3, 4, 5, 6, 7, 8, 9} no duplicates

#add function

data={263,73,383}
data.add(23)
print(data) #{73, 263, 23, 383}

data.add(9999)
print(data)  #{263, 73, 9999, 23, 383}

data.update([555,555],{73})
print(data) #{263, 73, 555, 9999, 23, 383}

data.update([555,555,999,0000,000.00],{73})
print(data) #{0, 263, 999, 73, 555, 9999, 23, 383}

#adding dictionary

#data.update({"dict":098})
#print(data)

data.update({"needict":98877})
print(data) #{0, 'needict', 263, 999, 73, 555, 9999, 23, 383}


#remove function

data.remove(23)
print(data)

# copy function
newdata=data.copy()
print(newdata) #{0, 263, 999, 73, 555, 9999, 'needict', 383}

# id will be different

print(id(data))
print(id(newdata))

