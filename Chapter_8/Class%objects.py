""" OOP: Object oriented Programming, decrease redundancy and increase code reusability,
   to map with the real world scenario we started using objects in code.
   Class--> Is a blueprint for creating object
"""
class Vehicle:
    car = "toyota"
    brand = "mercedes"

s1 = Vehicle()
print(s1.car)
print(s1.brand)

"""Constructor: Constructor is called when object of the class is created, constructor has no return types,
it has the same name as class name"""
class Student:
    name = "Ashfaq"
    def __init__(self,name, age, address ): #Paramtetarized constructor
        self.name = name
        self.age = age
        self.address = address
        print("Add a new student in the database: ")

s2 = Student("Ashfaq",23,"District Chitral")
print(s2.name, s2.age, s2.address)
s3 = Student("Qazi","24", "Tehsil mulkhow")
print(s3.name,s3.age,s3.address)

