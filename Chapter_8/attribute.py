""" Attributes: attributes are variables that store associated
 with a class Or it's object(instance) """
class Shop:
    area = "chitral Exports" #class attribute
    company = "Chitral brands and private limited" #class attribute
    def __init__(self):
        self.brand = "Chitrali_Ring" #object attribute
        self.price = 20000 #object attribute
s1 = Shop()
print(s1.brand,s1.company,s1.price)
print(Shop.area,"\n",Shop.company)
