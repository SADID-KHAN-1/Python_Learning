# recursion
# when a function calls itself repeatedly
#print n to i backwords
# also can say stack it means suppose n = 3 so it print 3,2,1 didnt 0 then revarse it chack 1 is print if then go 2 if it was print skip and go 3.  3,2,1, 1,2,3


# def show(n) :
#     if n == 0 :    #basse case 
#         return    #when return didnt give any value it return fun not value
#     print(n)
#     show(n-1)

# show(5)

''' print 5-1
🧠 Example with n = 5

    Call show(5)

        Condition: 5 <= 0 → False.

        Prints 5.

        Calls show(4).

    Call show(4)

        Prints 4.

        Calls show(3).

    Call show(3)

        Prints 3.

        Calls show(2).

    Call show(2)

        Prints 2.

        Calls show(1).

    Call show(1)

        Prints 1.

        Calls show(0).

    Call show(0)

        Condition: 0 <= 0 → True.

        Function returns immediately (base case).

        No print here.
'''
#print1-5 using recursion
# def show(n):
#     if n <= 0:
#         return
#     show(n-1)
#     print(n)

# show(5)
'''
🧠 Example with n = 5

    show(5) → calls show(4) (no print yet).

    show(4) → calls show(3) (no print yet).

    show(3) → calls show(2) (no print yet).

    show(2) → calls show(1) (no print yet).

    show(1) → calls show(0) (base case, returns).

    Now unwinding:

        Back to show(1) → prints 1.

        Back to show(2) → prints 2.

        Back to show(3) → prints 3.

        Back to show(4) → prints 4.

        Back to show(5) → prints 5.
'''
#factorial using recursion
#n! = n * (n-1)! #5! = 5*4! #recurrence relation

# def fact(n):
#     if n == 0 or n ==1:  #base case
#         return 1
#     else:
#         return fact(n-1) * n  # (n-1)! * n fact

# fact(5)
# print(fact(5))

'''
🧠 Step-by-step for fact(5)

    fact(5) → returns fact(4) * 5

    fact(4) → returns fact(3) * 4

    fact(3) → returns fact(2) * 3

    fact(2) → returns fact(1) * 2

    fact(1) → returns fact(0) * 1

    fact(0) → base case → returns 1

Now unwinding:

    fact(1) = 1 * 1 = 1

    fact(2) = 1 * 2 = 2

    fact(3) = 2 * 3 = 6

    fact(4) = 6 * 4 = 24

    fact(5) = 24 * 5 = 120

'''
#####practice_question################

#write a recursive function to calculate the sum of first n natural numbers.
# write a recursive function to print all elements in a list.hint : use list & index as parameters.

#write a recursive function to calculate the sum of first n natural numbers.
'''
def n_natural(n):
    if n == 0 :
        return 0
    
    return n_natural(n-1) + n
sum = n_natural(8)
print(sum)
'''

# write a recursive function to print all elements in a list.hint : use list & index as parameters.

def print_list(list, idx=0) :
    if idx == len(list) :
        return 
    print(list[idx])
    print_list(list , idx+1)

fruits = ["mango", "litchi","banana","apple"]

print_list(fruits)