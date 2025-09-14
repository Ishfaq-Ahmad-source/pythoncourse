"""Create a student class that take name and marks of three subjects as arguments in constructor,
  then creat a method to print the average? """
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def get_average(self):
        total = 0
        for value in self.marks:
            total += value
        avg = total / len(self.marks)
        print("Hi", self.name, "your average score is:", avg)

s1 = Student("Qazi", [99, 98, 97])
s1.get_average()
