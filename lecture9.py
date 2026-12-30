# del keyword (used to delete object properties or objects itself) /del s1.name/ /del s1/
# class Student:
#     def __init__(self,name):
#         self.name = name
# s1 = Student("sofian")
# print(s1.name)
# del s1.name
# print(s1.name)

# private(like)attributes and methods
# (conceptual implementations of python)((private attributes and methods are meant to be used only within the class and are not accessible from outside the clas))
class Person:
    __name = "anonymous"
    def __hello(self):
        print("hellow person")

    def welcome(self):
        self.__hello()

p1 = Person()        
print(p1.welcome())

# class Account:
#     def __init__(self, acc_no, acc_pass):
#         self.acc_no = acc_no
#         self.__acc_pass = acc_pass
        
#     def resert_pass(self):
#         print(self.__acc_pass)    

# acc1 = Account("123453", "akdaodf")
# print(acc1.acc_no)
# print(acc1.resert_pass())        
 
#  inheritance(when one class(child/derived)derives the properties and metods of another class(parent/base))*********
# single inheritance *******************************8
# class Car:
#     @staticmethod
#     def start():
#         print("car started...")

#     @staticmethod
#     def stop():
#         print("car stopped..")

# class ToyotaCar(Car):
#         def __init__(self,name):
#             self.name = name

# car1 = ToyotaCar("fortuner")
# car2 = ToyotaCar("prius")
# print(car1.start())

# multi level inheritance *****************************
# class Car:
#     @staticmethod
#     def start():
#         print("car start...")

#     @staticmethod
#     def stop():
#         print("car stopped..")

# class ToyotaCar(Car):
#         def __init__(self,brand):
#             self.brand = brand

# class Forture():
#     def __init__(self, type):
#         self.type = type

# car1 = Forture("disel")
# Car2 = start()    

# multiple inheritances *************************
class A:
    varA = "Welcome to class A"

class B:
    varB = "Welcome to class B"

class C(A, B):
    varC = "Welcome to class C"


c1 = C()

print(c1.varC)
print(c1.varB)
print(c1.varA)
# super mtehod( method is used to access methods of the parent class)
class Parent:
    def __init__(self):
        print("This is parent class")

class Child(Parent):
    def __init__(self):
        super().__init__()
        print("This is child class")

c1 = Child()
# class method (a class method is boound to the class and receives the class as an implicit first argument)
# note -static method can't access or modify class state and generally for utility.
class Person:
    name = "sofian"
    # def changeName(self, name):
    #     self.__class__.name = "rahul"
    @classmethod
    def changeName(cls,name):
        cls.name = name

p1 = Person()
p1.changeName("softwar")
print(p1.name)
print(Person.name)
# insted method ( used to self object )
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Student name:", self.name)
        print("Student age:", self.age)

s1 = Student("Karan", 20)
s1.display()
# class method ///////(- It uses @classmethod decorator.
# - It uses cls as the first parameter.
# - It can access and modify class variables.)
class Student:
    college = "ABC College"

    @classmethod
    def change_college(cls, name):
        cls.college = name

    @classmethod
    def display(cls):
        print("College name:", cls.college)

s1 = Student()

s1.display()

Student.change_college("vigan College")

s1.display()
# Static Method
# A static method is a method that does not need instance data or class data.
# - It uses the @staticmethod decorator.
# - It does not require self or cls.
# - It can be called using the class name or an object
class Student:

    @staticmethod
    def add(a, b):
        print("Addition:", a + b)

    @staticmethod
    def message():
        print("Welcome to Python")

Student.add(10, 20)
Student.message()
# 5. One program using all three methods
# This is an important program for understanding all three
class Student:

    college = "ABC College"

    def __init__(self, name):
        self.name = name

    # Instance Method
    def display(self):
        print("Student name:", self.name)

    # Class Method
    @classmethod
    def show_college(cls):
        print("College name:", cls.college)

    # Static Method
    @staticmethod
    def welcome():
        print("Welcome to Student Class")


s1 = Student("Karan")

s1.display()
Student.show_college()
Student.welcome()


#  6.Instance Method
# self → Object data
# Example: Student name, age, marks.

# Class Method
# cls → Class data
# Example: College name, company name.

# Static Method
# No self or cls → General operations
# Example: Addition, validation, calculations.


# we use @property decorator on any method in the class to use the method as a property
# using property ********************************
class Student:
    def __init__(self, name):
        self.name = name

    @property
    def get_name(self):
        return self.name

s1 = Student("Karan")

print(s1.get_name)
# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# another way of propaties ////////////////////////
class Student:
    def __init__(self, marks):
        self.marks = marks

    @property
    def result(self):
        if self.marks >= 35:
            return "Pass"
        else:
            return "Fail"

s1 = Student(80)

print(s1.result)
# ...........................................................................
# Easy trick: @property means method behaves like a variable.
# class Student:
#     def __init__(self, phy, math, eng):
#         self.phy = phy
#         self.math = math
#         self.eng = eng
#         self.percentage = str((self.phy + self.math + self.eng)/3) + "%"

# stu1= Student(98, 95, 66)
# print(stu1.percentage)

# stu1.phy = 88
# print(stu1.phy)

# polymorphism : operator overloading (when the same operator is allowed to have different meaning according to the context)
# operators and dunder function (addition , sub, multi, divi, maduletion)
class Complex:
    def __init__(self, real, img):
        self.real = real
        self.img = img

    def showNumber(self):
        print(self.real, "+", self.img, "j")

    def __sub__(self, num2):
        newReal = self.real - num2.real
        newimg = self.img - num2.img
        return Complex(newReal, newimg)


num1 = Complex(1, 3)
num1.showNumber()

num2 = Complex(4, 6)
num2.showNumber()

num3 = num1 - num2
num3.showNumber()

#  practies question
class Circle:
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return 3.14 * self.radius ** 2

    def parimeter(self):
        return 2 * (22/7) * self.radius

c1 = Circle(21)
print(c1.area())
print(c1.parimeter())

# 2qs
class Employee:
    def __init__(self, role, dept, salary):
        self.role = role
        self.dept = dept
        self.salary = salary
    def showdeatils(self):
        print("role = ", self.role)
        print("dept = ", self.dept)
        print("salary = ",self.salary)

class Engineer(Employee):
    def __init__(self, name, age):
        self.name = name
        self.age = age
        super().__init__("Engieer", "iT", "75,000")

engg1 = Engineer("Elon musk", 40)
engg1.showdeatils()

# 3rqs
class Order:
    def __init__(self, item, price):
        self.item = item
        self.price = price

    def __gt__(self, ode2):
        return self.price > ode2.price

ode1 = Order("chips", 20)   
ode2 = Order("tea",15)   

print(ode1 > ode2) 
