"""Polymorphism: Also called as operator overloading, when the
same operator allow to have different meaning according to the context
Here we work on Complex Numbers
"""
class Complex:
    def __init__(self, real, imag):
        self.real = real
        self.imag = imag

    def __str__(self):
        return f"{self.real} + {self.imag}i"

    def __add__(self, other):
        new_real = self.real + other.real
        new_imag = self.imag + other.imag
        return Complex(new_real, new_imag)

num1 = Complex(3, 6)
num2 = Complex(4, 2)

print("num1:", num1)   # uses __str__
print("num2:", num2)

num3 = num1 + num2     # calls __add__
print("num1 + num2 =", num3)