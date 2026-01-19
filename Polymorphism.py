Question 1
#Create a base class Shape with a method draw().
#Create derived classes Circle and Square that override the draw() method.

class Shape:
    def draw(self):
        print("Drawing a shape")

class Circle(Shape):
    def draw(self):
        print("Drawing a circle")

class Square(Shape):
    def draw(self):
        print("Drawing a square")

s = Shape()
c = Circle()
sq = Square()

s.draw()
c.draw()
sq.draw()
Question 2
#Create a class Animal with method sound().
#Create classes Cow and Lion that define their own sound.

class Animal:
    def sound(self):
        print("Animal makes a sound")

class Cow(Animal):
    def sound(self):
        print("Cow says Moo")

class Lion(Animal):
    def sound(self):
        print("Lion roars")

a = Animal()
c = Cow()
l = Lion()

a.sound()
c.sound()
l.sound()
Question 3
#Write a function show_action(obj) that calls a method action() of different objects.

class Car:
    def action(self):
        print("Car is moving")

class Bike:
    def action(self):
        print("Bike is riding")

def show_action(obj):
    obj.action()

c = Car()
b = Bike()

show_action(c)
show_action(b)
Question 4
#Create two classes Printer and Scanner, each having a method use().
#Call the method using objects of both classes.

class Printer:
    def use(self):
        print("Printing document")

class Scanner:
    def use(self):
        print("Scanning document")

p = Printer()
s = Scanner()

p.use()
s.use()
Question 5
#Create a class Vehicle with method move().
#Create Bike and Car classes that override the move() method.
class Vehicle:
    def move(self):
        print("Vehicle is moving")

class Bike(Vehicle):
    def move(self):
        print("Bike is moving")

class Car(Vehicle):
    def move(self):
        print("Car is moving")

v = Vehicle()
b = Bike()
c = Car()

v.move()
b.move()
c.move()
#Question 6
#Create three classes Student, Teacher, and Principal each having a method role().
Call the method using a loop.

class Student:
    def role(self):
        print("I am a student")

class Teacher:
    def role(self):
        print("I am a teacher")

class Principal:
    def role(self):
        print("I am a principal")

people = [Student(), Teacher(), Principal()]

for p in people:
    p.role()
Question 7
#Create a function display(obj) that calls the show() method of different classes.
class Book:
    def show(self):
        print("Showing book details")

class Pen:
    def show(self):
        print("Showing pen details")

def display(obj):
    obj.show()

b = Book()
p = Pen()

display(b)
display(p)
Question 8
#Create classes Dog and Cat with the same method name sound().
#Demonstrate polymorphism using function calling.
Answer (Code)

class Dog:
    def sound(self):
        print("Dog barks")

class Cat:
    def sound(self):
        print("Cat meows")

def make_sound(animal):
    animal.sound()

d = Dog()
c = Cat()

make_sound(d)
make_sound(c)
