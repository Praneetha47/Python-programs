#Polymorphism with user-defined classes
class Dog:
    def sound(self):
        return "Woof!"
class Cat:
    def sound(self):
        return "Meow!"
#Polymorphic behaviour
for animal in [Dog(),Cat()]:
    print(animal.sound())
