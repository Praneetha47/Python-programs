class Animal:
    def make_sound(self):
        print("Some generic animal sound.")
class Dog(Animal):
    def make_sound(self):
        print("Woof!")
class Cat(Animal):
    def make_sound(self):
        print("Meow!")
class Bird(Animal):
    def make_sound(self):
        print("Chirp-Chirp!")
#Polymorphic behaviour
animal=[Dog(),Cat(),Bird()]
for animal in animal:
    animal.make_sound()
