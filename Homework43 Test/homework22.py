class Animal:
    def speak(self): print("...")
class Dog(Animal):
    def speak(self): print("Woof!")
class Cat(Animal):
    def speak(self): print("Meow!")
for a in [Dog(), Cat()]:
    a.speak()