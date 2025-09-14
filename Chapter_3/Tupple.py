"""Tuple: Tuples are ordered collection of items,they store multiple
items in a single variable,tuples are unchangeable meaning we can not change
them after creation parenthesis() are used in tuple,
tuples are immutable we can not change after creation of it"""
tup = (2,5,6,7,8,9,0,1,3,4,3,3,)
print(type(tup))
print(tup[0])
print(tup[1])
print(tup[2])
print(tup[3])
print(tup[4])
# Slicing of tuple
print(tup[2:6])
print(tup[0:9:3])
print(tup[-4:])
print(tup[3::4])
# methods in tuple
print(tup.index(6))
print(tup.index(9))
print(tup.count(3))
print(tup.count(2))





