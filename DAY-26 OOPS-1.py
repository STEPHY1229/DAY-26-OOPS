# 17-2-26   DAY-26

#                                                     OBJECT ORIENTED PROGRAMMING SYSTEM (OOPS)

'''A CLASS CONTAINS ATTRIBUTES OR VARIABLES AND METHODS OR FUNCTIONS THAT CAN MANIPULATE THE DATA.

A CLASS IS THE BLUE-PRINT OF AN OBJECT.

AN OBJECT IS AN INITIATION OF A CLASS.

METHODS ARE FUNCTIONS DEFINE INSIDE THE BODY OF THE CLASS.'''


# OOPS SYNTAX:

'''class classname():
    name="Hani"
    age=23
    place="Hyd"
    def fname(self):
        print(statements.....)

a= classname()
a.fname()'''


# CLASS DECLARATION
# single user

'''class details():
    name="Hani"
    age=23
    place="Hyd"
    def display(self):
        print(self.name,self.age,self.place)

a=details()
#print(dir(a))
a.display()'''


# OBJECT INSTANTIATION (INSTANT)
# multiple users

'''class details():
    def data(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)

a=details()
print(dir(a)) #prints which directory it is
a.data("Manju",46,"Bvrm")
a.display()

a.data("Candy",2,"akvd")
a.display()

b=details()
b.data("Stephan",52,"Akvd")
b.display()

c=details()
c.data("Hani",23,"vjw")
c.display()

d=details()
d.data("Babloo",21,"Hyd")
d.display()'''


# OBJECT INITIALIZATION (CONSTRUCTOR USAGE __INIT__)

'''class details():
    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)

a=details("Manju",46,"Bvrm") # the objects can be written inside the class itself due to usage of constructor
a.display()

a=details("Stephan",52,"Akvd")
a.display()'''


# TASK : USE RUN-TIME

# MY EXPERIMENT-OUTSIDE FUNCTION
'''class details():
    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)

name=input("Enter Name:")
age=int(input("Enter Age:"))
place=input("Enter Place:")

a=details(name,age,place)
a.display()'''


# MAM TOLD - FIRST METHOD (INSIDE FUNCTION)
'''class details():
    def __init__(self):
        self.name=input("name:")
        self.age=int(input("age:"))
        self.place=input("place:")
    def display(self):
        print(self.name,self.age,self.place)


a=details()
a.display()'''


# MAM TOLD - SECOND METHOD (OUTSIDE FUNCTION)
class details():
    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)


a=details(input("Name:"),int(input("Age:")),input("Place:"))
a.display()


























