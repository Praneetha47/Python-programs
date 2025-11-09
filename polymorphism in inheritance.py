#Polymorphism in Inheritance(method overriding)
class animal:
    def speak(self):
        return "Some sound"
class dog(animal):
    def speak(self):
        return "Woof!"
class cat(animal):
    def speak(self):
        return "Meow!"

Animals=[animal(),dog(),cat()]
for a in Animals:
    print(a.speak())
