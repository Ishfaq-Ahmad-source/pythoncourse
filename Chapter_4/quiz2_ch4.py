"""Write a program to enter the marks of 3 subjects from the user and
store them in the dictionary. Start with an empty dictionary and add
one by one use subject name as key and marks as values?"""
marks = {}
a = int(input("Enter Phy marks : "))
marks.update({"Phy" :a})
a = int(input("Enter Bio marks : "))
marks.update({"Bio" :a})
a = int(input("Enter Chem marks : "))
marks.update({"Chem" :a})
a = int(input("Enter Maths marks : "))
marks.update({"Maths" :a})
print(marks)

# Figure out a way to store 9 $ 9.0 as separate value in the set(can take help of build_in data types)?
value = {
    ("float", 9.0),
    ("int", 9)
}
print(value)