# loops are used to repeat instructions
# use while loop when task parform in variable stoping loop means itrators
#while loops
#while condition :
# some work
# count = 1
# while count <= 5 :
#     print("hello")
#     count += 1

# print(count)

# i = 1

# while i <= 10000 :
#     print("this number is :", i)
#     i += 1

# practice question ----130 in test.py---------------------
# Break & Continue
#Break :used to terminate ith loop when encountered
#Continue :terminates execution in the current ineration & coutinues execution of the loop with the next iteration
'''
x = 0
while x <= 5:
    print(x)
    if x == 3:
        break
    #print(x)
    x += 1     '''
'''
x = 0
while x <= 5:
    print(x)
    if x == 3: # when condition is x == 3 move on 3 to 4 and continue
        x += 1
        continue
    #print(x)
    x += 1
    '''

# loops are used for sequential traversal. for traversing list,string, tuples etc.
#when traversal in data types use for loops
#for loops
#for el in list:
    #some work like print(el)

#for loop with else 
#for el in list:
#   some work
#else:
#   work when loop ends
'''

num = [1,2,3,4,5,6]
tup = (1,2,3,4,5)

for val in num :
    print(val)
'''
# str = ("ewfdsderefdsfewr")

# for char in str :
#     print(char)
# else :
#     print("end")
'''
str = ("ewfdsderefdsfewr")

for char in str :
    if char == "r" :
        print("o found")
        break
    print(char)
else:            # when loops break else do nothing but only print do printing
    print("end") # not this

print("end")  # print this 
'''
###############lets practice using for loop ##################################
# print the elements of the following list using a loop :
#[1,4,9,16,25,36,49,64,81,100]

# list = [1,4,9,16,25,36,49,64,81,100]

# for lis in list:
#     print(lis)

# #seach for a number x in this tuple
# x = 49
# tup = (1,4,9,16,25,36,49,64,81,100)
# for tu in tup :
#     if tu == x :
#         print()
#         #print(tup.index(x))
#         break

# #alternative
'''
x = 49
tup = (1,4,9,16,25,36,49,64,81,100)

for idx, val in enumerate(tup):   # enumerate gives index + value
    if val == x:
        print("Found at index:", idx)
        break

'''
#range()
# range funcrtions returns a sequence of numbers starting for 0 by default and increments by 1(by default), and stops before a specified number.
# range (start,stop,step)

# for el in range(5): #start
#     print(el)

# for el in range(1,5): #start,stop
#     print(el)

# for el in range(1,5,2) #start,stop,step
#print odd number form 1 to 100
'''for i in range(1,100,2):
    print(i)
#print even number form 1 to 100
for i in range (2,101,2):
    print(i)

    '''
################# lets pracrtice ################################
# using for & range()
# print number form 1 to 100
# print number form 100 to 1
# print the multiplication table of a number n.
'''
# print number form 1 to 100
for i in range (1,101):
    print(i)

#print number form 100 to 1
for num in range(100,0,-1):
    print(num)

# print the multiplication table of a number n.
inp = 5
for x in range(1,11):
    print(x * inp)
'''
# pass statement 
# pass is a null statement that does nothing .it is used as a placeholder for future code . like continue but differnt it do for future work
# for el in range(10):
#     pass

#################################################
#wap to find the sum of first n natural numbers(using while)
#wap to find the factorial of first n numbers(using for)

#wap to find the sum of first n natural numbers(using while)
n = 8
sum = 0
i =1

while i <= n:
    sum += i 
    i += 1
print("total sum =",sum)  
# using for loop 

n = 8
sum = 0

for i in range(1,n+1):
    sum += i
print("total sum =",sum)   # using for loop 

#wap to find the factorial of first n numbers(using for)
n = 8
factorial= 1

for i in range(1,n+1):
    factorial *= i
print("total factorial:" ,factorial) 

#factorial using while loop 
n = 8
fact = 1
i = 1
while i <= n:
    fact *= i
    i += 1

print("factorial = ",fact)