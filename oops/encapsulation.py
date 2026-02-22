class Bank:
    def __init__(self, owner:str , balane:int):
        self.owner=owner
        self.__balance=balane
    def deposite(self,amount:int):
        self.__balance+=amount
    def withdraw(self,amount:int):
        if amount<=self.__balance:
            self.__balance-=amount
        else:
            print("Insufficent balance")
    def CheckBalance(self):
        return self.__balance
    
acc=Bank("sara",12234)
# print(acc.__balance)
print(acc.CheckBalance())







# Parent class
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name} makes a sound.")

# Child class
class Dog(Animal):
    def speak(self):
        print(f"{self.name} says Woof!")

# Child class
class Cat(Animal):
    def speak(self):
        print(f"{self.name} says Meow!")

# Creating objects
dog1 = Dog("Buddy")
cat1 = Cat("Whiskers")

dog1.speak()  # Output: Buddy says Woof!
cat1.speak()  # Output: Whiskers says Meow!










# Create a class Vehicle with:

# Attribute: brand

# Method: start(), which prints "Vehicle is starting..."

# Then create a subclass Car that:

# Inherits from Vehicle

# Adds an attribute model

# Overrides start() to print "Car <brand> <model> is starting..."




class Vehicle:
    def __init__(self,brand):
        self.brand=brand
    def start(self):
        print("Vehicle is starting...")

class Car(Vehicle):
    def __init__(self,brand,model):
        super().__init__(brand)
        self.model=model
    def start(self):
        print(f"Car {self.brand} {self.model} is starting...")

Car1=Car("toyota",13)
Car1.start()
        

    



print("\n \n \n \n")

from abc import ABC, abstractmethod

# Abstract class
class Animal(ABC):
    @abstractmethod
    def make_sound(self):
        pass  # This method must be implemented by child classes

# Concrete class
class Dog(Animal):
    def make_sound(self):
        print("Woof!")

class Cat(Animal):
    def make_sound(self):
        print("Meow!")

# Create objects
d = Dog()
c = Cat()

d.make_sound()  # Woof!
c.make_sound()  # Meow!






# 🧪 Practice Task: Abstraction
# Create an abstract class called Shape with:

# Abstract method area()

# Then create two classes:

# Circle that calculates area using 3.14 * radius * radius

# Square that calculates area using side * side

# Then test both.


from abc import ABC , abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius
    def area(self):
        area=3.14*self.radius*self.radius
        print(area)

class Square(Shape):
    def __init__(self,side):
        self.side=side
    def area(self):
        area=3.14*self.side*self.side
        print(area)
        
area1=Circle(20)
area2=Square(30)

area1.area()
area2.area()

print("\n \n \n \n")

class Vechicle:
    def  __init__(self,color,speed):
        self.color=color
        self.speed=speed
    def drive(self):
        print(f"driving speed is:{self.speed}")
    def accerate(self):
        self.speed+=10
class Car(Vechicle):
    def __init__(self, color, speed):
        super().__init__(color, speed)


class Truck(Vechicle):
    def __init__(self, color, speed):
        super().__init__(color, speed)

car1=Car("green",80)
truck1=Truck("yellow",7)

car1.accerate()
car1.drive()
truck1.accerate()



class Addition:
    def calculate(self,a,b):
        return a+b
class Subtraction:
    def calculate(self,a,b):
        return a-b
class Mult:
    def calculate(self,a,b):
        return a*b
class division:
    def calculate(self,a,b):
        return a/b
    
calucaltor =[Addition(),Subtraction(),Mult(),division()]
a, b = 10, 5

for op in calucaltor:
    result = op.calculate(a, b)
    print(f"Result: {result}")



print("\n \n \n \n")


class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print(f"Name of student {self.name} age is {self.age}")
    def __del__(self):
        print(f"Name of student {self.name} age is {self.age} is deleted")


# s1=Student("aiman",23)
# s1.display()
# del s1
# s1.display()














class Engine:
    def start(self):
        print("Engine started")

class Car:
    def __init__(self):
        self.engine = Engine()

    def start(self):
        self.engine.start()

car = Car()
car.start()
