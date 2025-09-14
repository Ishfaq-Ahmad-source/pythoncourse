"""An Operator is a symbol that perform certain operation on two Operands,
 operators are special symbols that perform operations on variables and values"""
from math import remainder

# Arithmatic Operator:
a = 10
b = 30
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a % b)   #finds remainder
print(a ** b)  #finds a the power b (a^b)
print(a // b)  #floor division
# Relational/Comparison Operators: It Compares two values and gives a single result in the boolean
a = 5
b = 10
print(a == b)
print(a != b)
print(a > b)
print(a >= b)
print(a < b)
print(a <= b)
# Assignment Operators:
num = 20
num += 10
print("num :", num)
num -= 5
print("num :",num)
num *= 3
print("num :",num)
num /= 4
print("num :",num)
num %= 6
print("num :",num)
num **=2
print("num :",num)
num //= 3
print("num :",num)
# Logical Operators:
a = 43
b = 23
print((a < b) and (a < b))
print((a > b) and (a > b))
print((a > b) or (a > b))
print((a > b or a < b))
is_active = True
print(not is_active)  # Output: False
is_logged_in = False
print(not is_logged_in)  # Output: True
# Logical AND
print(True and True)     # True
print(True and False)    # False
# logical OR
print(True or False)     # True
# logical NOT
print(not True)          # False
# Type Conversion: There are two types of type conversions
# 1. Conversion: The type python interpreter convert automatically, we  should not have to specify separately
a = 2
b = 4.53
sum = a + b
print(sum)
# 2. Type Casting: In which we will have to do the type conversion of datatypes manually
c = int("434")
d = 53
e = int(5.445)
print(type(c))
print(type(e))
sum = (c+d+e)
print(sum)




