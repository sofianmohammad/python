# oop in python : to map with real scenarios,we started using objects in code.this iis called object oriented program
# class and object in python (calss is blue print for creating objects)
class bottle:
    name = "water"
s1 = bottle()
print(s1.name)
# init function: constructor /// (all classes have a fuction called -int-(),which is
#  always executed when the object is beimg initiated)/////
# class Student:
#     def __init__(self,fullname):
#         self.name = fullname
#         print("i am adding new student inn data base")
# s1 = Student("karan")
# print(s1.name)

#  class and instance arrtributes (class.attr)(obj.attr)///// first we write class after inside
#  of the constractor write object with mmoslty using init step//////

# class Student:
#     college_name = "abc collage"
#     def __init__(self,name,marks):
#         self.name = name
#         self.marks = marks
#         print("i am adding new student inn data base")
# s1 = Student("karan",98)
# print(s1.name,s1.marks)
# print(s1.college_name)
# class Student:
#     college_name = "Scient Institution Technology College"

#     def __init__(self, name, age, marks):
#         self.name = name
#         self.age = age
#         self.marks = marks

# # Creating objects outside the class
# s1 = Student("Sofian", 20, 98)
# print(s1.name, s1.marks)

# s2 = Student("Karan", 21, 85)
# print(s2.age)
# print(s1.college_name)

# metod process (method are functions that belong to object)////////
# class Student:
#     college_name = "Scient Institution Technology College"

#     def __init__(self, name, age, marks):
#         self.name = name
#         self.age = age
#         self.marks = marks

#     def welcome(self):
#         print("Welcome to student",self.name)

#     def get_marks(self):
#         return self.marks

# s1 = Student("Sofian", 20, 98)

# s1.welcome()
#     print(s1.get_marks)


# practies question 1qs
# class Student:
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks
#     def get_avg(self):
#         sum=0
#         for val in self.marks:
#             sum +=val
#         print("hi",self.name,"your avg score is : ", sum/3)
# s1 = Student("karan",[87,88,98])    
# s1.get_avg()

# class Student:???????????????? ex program
#     def __init__(self, age, height):
#         self.age = age
#         self.height = height

# s1 = Student(20, 5.6)
# print("Student age:", s1.age)
# print("Student height:", s1.height)???????????

# decorators allow us to wrap another function in order to extend the behaviour of the wrapped function , without permanently 
# modifiying  ///static methods (that don't use the self parameter (work ar class level))//////////
class Student:
    @staticmethod
    def hello():
        print("Welcome to new vlog")
Student.hello()

# mostly important of Abstraction''''''''''''''''''''++@@@+++++++*****************
#  (hiding the implentation details of class and only showing the esential features the user)****
class Car:
    def __init__(self):
        self.acc = False
        self.brk = False
        self.clutch = False

    def start(self):
        self.clutch = True
        self.acc = True
        print("car stated..")
car1 = Car()
car1.start()  
     
# Encapsulation (wrapping data and functions into a single unit(oject))*************
# lets practies qestion 
# create account calss with 2 attributes balance and account no. create methods for debit,credit and printing the balance
class Account:
    def __init__(self, bal, acc):
       self.balance = bal
       self.account_no = acc 
    #    debit method
    def debit(self, amount):
        self.balance -= amount
        print("Rs.", amount, "was debited")
        print("total balance = ", self.get_balance())
         
    def credit(self, amount):
        self.balance += amount
        print("Rs.", amount, "was credit")   
        print("total balance = ", self.get_balance()) 

    def get_balance(self):
        return self.balance    

acc1 = Account(10000,12345)
acc1.debit(1000)
acc1.credit(500)
acc1.credit(50000)
acc1.debit(10000)