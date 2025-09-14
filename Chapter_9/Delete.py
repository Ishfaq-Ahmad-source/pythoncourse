class Student:
    def __init__(self, name):
        self.name = name

s1 = Student("Ishfaq")
print(s1.name)   # prints Ishfaq

del s1.name      # deletes the attribute

if hasattr(s1, "name"):
    print(s1.name)
else:
    print("Attribute 'name' does not exist")
