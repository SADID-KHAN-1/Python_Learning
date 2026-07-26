# input in python

# input() statement is used to accept value(using deyboard0) form user

# input() # result for input() is always a str
# int(input()) #int
# float(input()) #float

name = input("enter your name :")
print(name)


#but some_case
num1 = input("enter first num  :")
num2 = input("enter secount num:")

print(type(num1))
sum = num1 + num2
print(type(sum))

#solution
num1 = int(input("enter first num  :"))
num2 = int(input("enter secount num:"))

print(type(num1))
sum = num1 + num2
print(type(sum))