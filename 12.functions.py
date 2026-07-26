# functions  in  python
# block of statements that perform a specific task.
#def func_name(param1,param2):function definitation
#   some work
#   return val
#func_name(arg1,arg2) # function call
#code repeite or/ redundents
'''
a = 5
b = 10
sum = a + b
print(sum)

'''
'''
def calc_sum(a,b):   # function definitation (here pass param1, param2)
    sum = a + b
    print((sum))


calc_sum(5,10)  # function call (here pass arg1, arg2)

'''
# #function definitation 
# def calc_sum(a,b): # parameters
#     return a + b

# sum = calc_sum(24,26)    # function call : arguments
# print(sum)

# # function without paramiter
# def print_hello():
#     print("hello")

# print_hello()           #its print hello didnt hello

# output = print_hello()  
# print(output)    # it give answer none becouse this fun ret none




# # if you ret something
# def calc_avg(a,b,c) :
#     sum = a + b + c
#     avg = sum/3
#     print(avg)   #its print something
#     return avg    #  its give return something

# calc_avg(34,56,77)



# function in python

# function type 2 types build-in and user defined function
# build-in function 
# print()
# len()
#type()
# range()



# defoult parameters
#assigning a default value to parameter , which is used when no argument is passed
# def calc_prod (a=1,b=2) :
#     print(a*b)
#     return(a*b)

# calc_prod()   # if you cannt pass anything defoult value will use

# # you can also
# def calc_prod (a,b=2) :   # none value first
# you cant 
#def calc_prod (a=1,b) :none value first last not exceptable

# practice ####################################
# waf to print the length of a list (list is the parameter)
#waf to print the elements of a list in a single line .(list is the parameter)
# waf to find the factorial of n ( n is the paramenter)
# waf to convert usd to inr 

# waf to print the length of a list (list is the parameter)
'''
cities = ["dhaka","sylet","chittagong","rangpur","rajshahi"]
heros = ["tony","thor","hulk","wanda","panther"]

def print_len(list):
    print(len(list))

print_len(cities)

'''
#waf to print the elements of a list in a single line .(list is the parameter)
'''
heros = ["tony","thor","hulk","wanda","panther"]

def print_list(list):
    for item in list :
        print(item, end =" ") # its print the list in same line stop next line by using end =" " its cancal by defoult value end = \n

print_list(heros)
print()
'''
# waf to find the factorial of n ( n is the paramenter)

'''
def find_fact(n) :
    fact = 1
    for i in range(1, n+1):
        fact *= i
    print(fact)

find_fact(5)

'''
'''
def converter(usd_val):
    inr_val = usd_val * 83
    print(usd_val,"USD=",inr_val,"INR")

converter(456)

'''