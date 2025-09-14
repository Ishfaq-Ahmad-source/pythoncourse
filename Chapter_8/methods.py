# Methods: Methods are functions that belongs to objects
""" Attributes: attributes are variables that store associated
 with a class Or it's object(instance) """
class Shop:
    area = "chitral Exports"  # class attribute
    company = "Chitral brands and private limited"  # class attribute

    def __init__(self):
        self.brand = "Chitrali_Ring"  # object attribute
        self.price = 20000  # object attribute

    def welcome(self):  # method in Python
        print("welcome to the Chitral Ring Point")

s1 = Shop()
s1.welcome()
print(s1.brand, s1.company, s1.price)
print(Shop.area, "\n", Shop.company)
