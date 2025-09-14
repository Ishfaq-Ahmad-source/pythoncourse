"""conditional Statements: conditional statements allow us to execute
different block of code based on specific condition are True or False."""
light = input("Enter light level: ")
if light == "green":
    print("Go")
elif light == "red":
    print("Stop")
elif light == "Yellow":
    print("Look")
else:
    print("Light is broken")

# Grade students based on marks
marks = int(input("Enter student marks: "))
if marks >= 90:
    grade = "A"
elif marks >= 80:
    grade = "B"
elif marks >= 70:
    grade = "C"
elif marks >= 60:
    grade = "D"
elif marks >= 50:
    grade = "E"
else:
    grade = "F"
print("Grade:", grade)

# Nesting: Is refer to placing one or more conditional statements inside another conditional statements
age = 54
if age >= 18:
    if age <= 60:
        print("Can drive")
    else:
        print("Can not drive")
else:
    print("Can not drive")

