class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display_info(self):
        print(f"name {self.name} , Age {self.age}")


student1=Student("aiman",123)
student1.display_info()


# a class called Car that stores brand and year,
#  and has a method called show_car() to display the car's info.


class Car:
    def __init__(self , brand:str , year:int):
        self.brand=brand
        self.year=year
    def show_car(self):
        print(f" brand of car is :  {self.brand} \n Year is : {self.year} ")

Car1 = Car("toyota",2024)
Car1.show_car()

Car2 = Car("coroolaa",2026)
Car2.show_car()