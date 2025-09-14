"""Static Methods: The methods that do not use self parameter(work at class level).
Decorators: Decorators allows us to wrap another function in order to extend
the behaviour of the wrap function, without permanently  modifying it """
# Abstraction:Hiding implementation detail of a class and only showing the essential features to the user.
class Car:
    def __init__(self):
        self.acc = False
        self.brk = False
        self.clutch = False
    def start(self):
        self.clutch = True
        self.acc = True
        print("Car started")

s1 = Car()
s1.start()
