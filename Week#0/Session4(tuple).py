#Tuple
#ordered, immutable,allows duplicate
Data=(22,22,24,453,"arasi",True,False)
print(Data,"before adding the data")

#Accessing Data
print(Data[0])
print(Data[1])
print(type(Data))

#built in methods
 
#Data[8]="new value" #immutable
#print(Data) #Error- TypeError: 'tuple' object does not support item assignment  




print("count of 22 in Tuple:",Data.count(22))
print("Index of 22 in Tuple",Data.index(22))

# Dataset which is not duplicate and not changed
#during run time we can use Tuple

#([{}])
mixed_data=[("name",
             [
                 {"f_name":"ravi","lname":"kumar"},
                 {"f_name":"avi","lname":"umar"}
             ]
            )]

print(type(mixed_data))
for str, data_list in mixed_data:
    print("The First Element in the tuple:",str)
    print("The Type of First Element in tuple:",type(str))
    print("The Second Element in the Tuple:",data_list)
    print("The Type of Second Element:",type(data_list))
    for person in data_list:
        print(person["f_name"])
    

