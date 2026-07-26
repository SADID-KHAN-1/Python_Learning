#py_info.txt 1-57
'''types of operators

operator = an operatoris a symbol that performs a certain operation between operands (a + b ) here + is operator and a,b is operands

1.Arithmetic operators(+,-,*,/,%,**) #use for mathematics operations
2.Relational/comparson operators(==,!=,<,>,<=,>=)
3.assignment operators(=,+=,-=,*=,/=,%=,**=)
4.logical operators(not, and , or)
5.bitwise operators (
&	Bitwise AND            x & y
|	Bitwise OR	           x | y
~	Bitwise NOT            ~x
^	Bitwise XOR	           x ^ y
>>	Bitwise right shift	   x>>
<<	Bitwise left shift	   x<<)

6.identity operator (is, is not)
7.membership (in , in not)'''

#1.Arithmetic operators(+,-,*,/,%,**)#use for mathematics operations
a = 5
b = 2
add = print(a + b)
sub = print(a - b)
multi=print(a * b)
div = print(a / b)
modul=print(a % b)
power=print(a **b)

# Relational/comparson operators(==,!=,<,>,<=,>=) always give you boolean value means (true , false)

equtoo =  print(a == b)
notequto= print(a != b)
greater = print(a > b)
greatereqyu=print(a >= b)
lessdan  = print(a < b)
lessdanequ= print(a <= b)

#3.assignment operators(=,+=,-=,*=,/=,%=,**=)
num = 10
num = num + 10 # or num += 10
num -= 10
num *= 10
num /= 10
num %= 10
num **= 10

#4.logical operators(not, and , or)

x = 50
y = 30

not_operator = print(not False) # give oposite answer means True
not_operator = print(not True) # give oposite answer means False
not_operator = print(not (x > y)) # give oposite answer means False

val1 = True
val2 = True
and_operator = print (val1 and val2) # when both are true then true rether than False
and_operator = print( (x + y == 80) and (x - y == 20)) # when both are true then true rether than False

and_operator = print( (x + y == 80) and (x - y == 30)) # when both are true then true rether than False


 # in or operator # if any one is true means true ratherthan Folse

val3 = True
val4 = False
or_operator = print (val1 or val2)
or_operator = print (val3 or val4)

or_operator = print( (x + y == 80) or (x - y == 20)) # if any one is true means true ratherthan Folse

or_operator = print( (x + y == 80) or (x - y == 30)) # if any one is true means true ratherthan Folse
or_operator = print( (x + y == 70) or (x - y == 30)) # if any one is true means true ratherthan Folse


