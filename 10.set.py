# set in python
# set is the collection of the unordered items
# each element in the set must be unique & immutable.
#set is muitable but element immuitable
#can't store list and dictionary in sets .but others can like string , tuple, int, float
#set is unordered means if use write unordered like first 4 then 3 or 2 its automatically give currect order

nums = {1,2,3,4,2,4,1,5,14,"hello",5,"world",2}
print(nums)  #show {1, 2, 3, 4, 5, 14}

nums = {1,2,3,4}
set2 = {1,2,2,2} #repeated elements stored only once .so it resolved to {1,2}

null_set = set()  #empty set syntax

#set methods
print(null_set.add(1))
print(null_set.add(2))
print(null_set.add(3))
null_set.update([1, 2, 3, 4])   # adds multiple items at once
print(null_set)
print(null_set.remove(1))
print(null_set)

print(null_set.pop()) #  give rendom value form null_set
print(null_set)

print(null_set.clear())
print(null_set)

# set methods
# .union() #combines both set values & return new
# .intersection() #combines common values & returns new

set1 = {1, 2, 3}
set2 = {2, 3, 4}
print(set1.union(set2)) #{1, 2, 3, 4}
print(set1.intersection(set2))  #{2,3}