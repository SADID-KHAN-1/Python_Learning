# # # Let's practice
# # #input 2 number and print sum or them
# # first = int(input("enter your first num :"))
# # secound = int(input("enter your secound num :"))

# # sum = first + secound
# # print(sum)


# # wap(write an program) to input side of a square & print its area

# # in square it's all side's size is equal so area will be --> area = side * side

# side = int(input("enter square side :"))

# area = side * side #/ area = side ** 2 #power 2
# print (area)

# #wap to input 2 floating point numbers & print their average.
# first_float = float(input("enter your first num :"))
# sec_float  =  float(input("enter your sec num :"))

# average = (first_float + sec_float) /2



# wap to input 2 int numbers , a and b.
# Print True if a is greater than or equal to b . if not print False.
# a = int(input("enter a value :"))
# b = int(input("enter a value :"))

# print(a > b)

# print(a >= b or a > b)



##################  first finish here #######################################

#wap  to input user's first name & print its length
'''
first_name = input("Enter your first name :")
print(len(first_name))

#wep to find the occurrence of '$' in a String
str = "hi . $ i am $ .and $"
print(str.count("$")) '''

##############################################################################
#lets practice
#wap to check if a number entered by the user is odd or even . # hind if that num devide by 2 and == 0 means even if not odd use % (num%2 == 0)
'''
num = int(input("enter your number :"))

if(num % 2 == 0):
    print("even")
else:
    print("odd")

#wap to find the greatest of 3 numbers entered by the user.
a = int(input("enter your first number :"))
b = int(input("enter your secound number:"))
c = int(input("enter your third number:"))
if (a >= b and a >= c) :
    print("this is biggest number :", a)
elif (b >= c):
    print("secound number is the biggest:", b)
else:
    print("third is largest", c)
#wap to check ir a number is a multiple of 7 or not.

numb = int(input("enter your number :"))
if(x % 7 == 0):
    print("multiple of 7")
else :
    print("not a multiple")
    '''
#################################################################################
#let's practice
#wap to ask the user to enter names of their 3 favorite movies & store them in a list.
'''
movies = []
mov1 = input("enter  1st movie name:")
mov2 = input("enter  2nd movie name:")
mov3 = input("enter  3rd movie name:")
movies.append(mov1)
movies.append(mov2)
movies.append(mov3)
print(movies)            '''
#or movies.append(input("enter 1st movie name :"))
#but can't do 
'''movies.append(mov1 = input("enter 1st number :"))
movies.append(mov1,mov2,mov3) not possible
also you can do 
movies.extend([mov1,mov2,mov3])'''
#wap to check if a list contains a palindrome of elements(hint: use copy()method)
#palindrome word = maam,racecar,. means your read f to l same and l to f same
'''
list = [1,2,3,2,1]
list1 = [1,"abe","abc",1]
list3 = [1,2,3]

copy_list = list.copy()
copy_list.reverse()

if (copy_list == list):
    print("palindrome")
else:
    print("not palindrome")

copy_list3 = list3.copy()
copy_list3.reverse()
if (copy_list3 == list3):
    print("palindrome")
else:
    print("not palindrome")
    '''
'''
#wap to count the number of students with the "A" grade in the following tupld
grade = ("c","d","a","a","b","b","a")

print(grade.count("a"))

#store the above values in a list & sort them from "a" to "d"

grades = list(grade)
grades.sort()
print(grades)
'''
# let's Practice Loops
# print numbers from 1 to 100
# print numbers from 100 to 1
# print the multiplication table of a number n
# print theelenemts of the following list using a loop :
#[1,4,9,16,25,36,49,64,81,100]
# search for a number x in this tuple using loop:
#(1,4,9,16,25,36,49,64,81,100)
'''
# print numbers from 1 to 100
num = 1
while num <= 100:
    print(num)
    num += 1

# print numbers from 100 to 1

num = 100
while num >= 1:
    print(num)
    num -= 1
'''
'''# print the multiplication table of a number n
i = 1
n = int(input("enter your number:"))

while i <= 10 :
    print(i * n)
    i += 1
'''
'''# print theelenemts of the following list using a loop :
#[1,4,9,16,25,36,49,64,81,100]
idx = 0
x = [1,4,9,16,25,36,49,64,81,100]

while idx < len(x) :
    print(x[idx])
    idx += 1
    '''
    # search for a number x in this tuple using loop:
#(1,4,9,16,25,36,49,64,81,100)
'''
x = 0
lis = (1,4,9,16,25,36,49,64,81,100)
i = int(input("enter yur number:"))
while x < len(lis) :
    if lis[x] == i :
        print("found in :" , x)
    x += 1
    else:  # remove else of remove x += 1 and give x in exgect num
        print("the number is not in list") # or use else out of loop 
'''
'''lis = (1,4,9,16,25,36,49,64,81,100)
i = int(input("Enter your number: "))

for index, value in enumerate(lis):   # enumerate gives index + value
    if value == i:
        print("Found at index:", index)
        break
else:
    print("The number is not in the tuple")
'''
i = 1
while i <= 5 :
    print(i)
    if i == 3 :
        break
    i += 1
print("end of loop")