#Tuple in python
# a build-in data type that lets us create immutable sequences of values.
# same like list just use () not [] and immutable

tup = (2,3,4,5,2,4,5,6,7,8,4,9)
print(tup)
print(type(tup))
# if you went to create tuple must use (1,) not(1) becouse (1) is int not tuple

#tuple methods
tupl = (2,1,3,1,5)
print(tupl.index(2))
print(tupl.count(1))

#practice in test.py in  line of 80 ------------------------------------
#nested tuple
movies = (
    ("Inception", "Interstellar"),
    ("Avengers", "Iron Man"),
    ("Parasite", "Oldboy")
)

print(movies[1])      # ('Avengers', 'Iron Man')
print(movies[1][0])   # Avengers
