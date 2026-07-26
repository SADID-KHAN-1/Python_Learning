# string is data type that stores a sequence of characters
#string is immutable means can change
# Basic operations
#concatenation
a = "hello"+ "world"
print(a)

#indexing

#start_learning
#0123456789101112

#Slicing
#Accessing parts of a string
#str[starting_idx: ending_idx] #ending idx is not included
# str = "learnstring"
# str[1:4] is ear not add n last idx didnt count
# str[:4] start with 0 to 4 idx
# str[1:] 1(0 idx) to len(str)
# negative index
#str[-3:-1] in g is not include becouse last idx didnt include
str = "learnstring"

print(str.endswith("ng"))   # True → because "learnstring" ends with "ng"

print(str.capitalize())     # "Learnstring" → first letter uppercase, rest lowercase

print(str.replace("e","a")) # "laarnstring" → replaces all 'e' with 'a'

print(str.find("s"))        # 5 → index of first 's' in "learnstring"

print(str.find("z"))        # -1 → not found, so returns -1

print(str.count("in"))      # 1 -> in appears once

now practice in text.py line -- 40
