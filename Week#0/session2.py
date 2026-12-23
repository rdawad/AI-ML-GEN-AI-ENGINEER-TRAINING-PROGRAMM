

print("=" *60)
print("Dictionary")
#ordered,mutable,sorted ,no duplicates
claim_data={'cliam_id':"C001",'amount':1200.0,'status':"pending",'version':True}
# keys
print(claim_data.keys())
# Values
print(claim_data.values())

boolval=claim_data.get("version")
#to know the type of values
print(type(boolval))

#to change the key value
claim_data.update({"status":"approved"})
print(claim_data)

#I can change value in to diff type
claim_data.update({"status":False})
print(claim_data)

#to get the value of 1 particular key
value=claim_data.get("status")
type(value)

#pop
#popitem, clear

#popitem() 
# removes and returns the last inserted key-value pair from a dictionary.
result=claim_data.popitem()
print(result)

print(claim_data)


#clear() 
# removes all key-value pairs from a dictionary. It makes the dictionary empty.

claim_data.clear()
print(claim_data)
