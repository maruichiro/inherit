# 1. Single Inheritance
class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"Hello, my name is {self.name}.")

class Student(Person):  # Single inheritance
    def study(self):
        print(f"{self.name} is studying.")

# 2. Multiple Inheritance
class Employee:
    def __init__(self, job_title):
        self.job_title = job_title

    def work(self):
        print(f"I work as a {self.job_title}.")

class Athlete:
    def __init__(self, sport):
        self.sport = sport

    def train(self):
        print(f"I train in {self.sport}.")

class WorkingAthlete(Employee, Athlete):  # Multiple inheritance
    def __init__(self, job_title, sport):
        Employee.__init__(self, job_title)
        Athlete.__init__(self, sport)

    def balance(self):
        print(f"I balance my job as {self.job_title} and training in {self.sport}.")

# 3. Multilevel Inheritance
class Animal:
    def eat(self):
        print("This animal eats Meat.")

class Mammal(Animal):
    def walk(self):
        print("This mammal walks on land.")

class Lion (Mammal):  # Multilevel inheritance
    def roar(self):
        print("The lion roar loudly.")

# 4. Hierarchical Inheritance
class Vehicle:
    def move(self):
        print("This vehicle can move.")

class Car(Vehicle):
    def drive(self):
        print("The car is being driven.")

class Bike(Vehicle):
    def ride(self):
        print("The bike is being ridden.")

# 5. Hybrid Inheritance (Combination of multiple + hierarchical)
class Teacher(Person):  # Inherits from Person
    def teach(self):
        print(f"{self.name} is teaching students.")

class Researcher:
    def research(self):
        print("I am conducting research.")

class Professor(Teacher, Researcher):  # Hybrid inheritance
    def guide(self):
        super().teach()   # Calls Teacher's method (which inherits Person)
        self.research()   # Calls Researcher's method
        print(f"{self.name} guides students in both teaching and research.")

# ---------------------------
# Demonstration of all types
# ---------------------------

print("=== Single Inheritance ===")
s = Student("Maruichiro")
s.introduce()  # inherited from Person
s.study()

print("\n=== Multiple Inheritance ===")
wa = WorkingAthlete("Programmer", "Basketball")
wa.work()      # from Employee
wa.train()     # from Athlete
wa.balance()

print("\n=== Multilevel Inheritance ===")
d = Lion()
d.eat()        # from Animal
d.walk()       # from Mammal
d.roar()

print("\n=== Hierarchical Inheritance ===")
c = Car()
c.move()       # from Vehicle
c.drive()

b = Bike()
b.move()       # from Vehicle
b.ride()

print("\n=== Hybrid Inheritance ===")
p = Professor("Dr. Smith")
p.introduce()  # from Person via Teacher
p.teach()      # from Teacher
p.research()   # from Researcher
p.guide()      # Hybrid method combining both