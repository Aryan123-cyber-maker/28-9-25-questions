class Animal:
    def eat(self):
        print("This animal is eating")

class Mammal(Animal):
    def walk(self):
        print("It is walking")

class Dog(Mammal):
    def bark (self):
        print("woof")

dog1 = Dog()
dog1.eat()
dog1.walk()
dog1.bark()