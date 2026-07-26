# type conversion 
#2 types use here . conversion and casting
# conversion = py interprater do it automatically
# casting = canvart type menually

#conversion
a = 2
b = 4.25
sum = a + b
print(type(sum)) #python do it automatically

#casting
c = "4"       #string
d = 6.20      #float

#sum1 = (c + d) # give error

e = int(c)
sum1 = (e + d)

# But dodnt work on some case like
x = "variable"
y = 345

# z = int(x)
# print(z + y)  #cant possible