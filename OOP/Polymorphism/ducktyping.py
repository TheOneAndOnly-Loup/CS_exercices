class Animal:
    talks = True
    walks = True

    def sound(self):
        print("This animal talks")

class Dog(Animal):

    def sound(self):
        print("woof")

class RobotCat:
    talks = True
    walks = False
    
    def sound(self):
        print("Beep Boop Meow")

a = Animal()
d = Dog()
rc = RobotCat()

animals = [a, d, rc]

for x in animals:
    x.sound()
    print(x.talks)