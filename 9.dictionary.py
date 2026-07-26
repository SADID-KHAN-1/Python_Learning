#dictionary in python 
# Dictionaries are used to store data values in key:value pairs

#they are unordered(hav'nt index) muitable(changable)&don't allow duplicate keys
#you can store string , tuple , list in value but can't use list  in keys .becouse list is muitable but we can't change key.

dict = {
    "name" : "dictionary",
    "cgpa" : 5.0 ,
    "marks" : (98, 97,95)
}
print(dict)
print(dict["name"])
print(dict['cgpa'])
print(dict["marks"])


#dict["key"] = "value" change key  value of key in dict #Means overwrite in all value
dict["name"] = "new_dictionary"
dict["surename"] = "data_type"
print(dict)

#nested dictionary
movies = {
    "SciFi": {"Inception": 2010, "Interstellar": 2014},
    "Marvel": {"Avengers": 2012, "Iron Man": 2008}
}

print(movies["SciFi"]["Interstellar"])  # 2014

#dictionary methods

mydict = {
    "name" : "dictionary",
    "cgpa" : 5.0 ,
    "marks" : (98, 97,95)
}
print(mydict.keys()) #return all keys
print(mydict.values())
print(mydict.items()) #returns all (key,val)pairs as tuples

#why use get we can do without get
print(mydict["name"])
print(mydict.get("name"))

# but if here
#print(mydict["name2"])   #give error
print(mydict.get("name2")) #give none thats why
# mydict.update() #insert the specified items to the dictionary
new_dict ={"name" : "new_dicionary", "age" : 25}
mydict.update(new_dict)   #overwrites
#print(mydict.update(new_dict))

print(mydict)