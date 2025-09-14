"""
Inheritance in Python: Inheritance allows one class (child/derived) to acquire properties and behaviors
from another class (parent/base).
Types of Inheritance:
1. Single Inheritance    → A derived class inherits from a single base class.
2. Multilevel Inheritance → A chain of inheritance where one class inherits from another.
3. Multiple Inheritance  → A derived class inherits from multiple base classes.
"""

# 1 → Single Inheritance
class Animal:
    def speak(self):
        print("This animal makes a sound.")

class Dog(Animal):
    def speak(self):
        print("The dog barks.")

dog = Dog()
dog.speak()

# 2 → Multilevel Inheritance
class Grandparent:
    def show_grandparent(self):
        print("I am the grandparent.")

class Parent(Grandparent):
    def show_parent(self):
        print("I am the parent.")

class Child(Parent):
    def show_child(self):
        print("I am the child.")

child = Child()
child.show_grandparent()
child.show_parent()
child.show_child()


# 3 → Multiple Inheritance
class Swimmer:
    def swim(self):
        print("The duck can swim.")

class Flyer:
    def fly(self):
        print("The duck can fly.")

class Duck(Swimmer, Flyer):
    def quack(self):
        print("The duck says quack!")

duck = Duck()
duck.swim()
duck.fly()
duck.quack()
