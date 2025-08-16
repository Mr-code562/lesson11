#Write a program to create a base class that consists of two functions - one to display a value, and another function is an abstract method. Next, create a subclass that consists of a method similar to the abstract method. Finally, showcase how Abstraction is being implemented in this example.
from abc import ABC, abstractmethod

class ABCClass(ABC):
    def print( self, x):
        print(x)
    @abstractmethod
    def task(self):
        print("We are inside ABC Class.")

class TestClass(ABCClass):
    def task(self):
        print("We are inside TestClass.")
ob = TestClass()
ob.task()
ob.print(44)
#Write a program to implement abstraction on animal class (base class). The abstract method will be move will display what subclasses can do. Subclasses can be something like - Human, Dog.


class Animal(ABC):
    @abstractmethod
    def move(self):
        pass

class Cat(Animal):
    def move(self):
        print("I can walk")

class Snake(Animal):
    def move(self):
        print("I can sliver")

c = Cat()
c.move()

s=Snake()
s.move()
#Write a program to create two classes for two different countries that consist of three methods to display the following information of respective country - capital, language and type of country. Then, use Polymorphism to create a common interface for both classes.
class China:
    def type(self):
        print("China is developing country.")
    def language(self):
        print("Peaple use Mandarin to communicate.")
    def capital(self):
        print("Beijing is the capital of China.")

class USA:
    def type(self):
        print("USA is developed country.")
    def language(self):
        print("Peaple use English to communicate.")
    def capital(self):
        print("Washington DC is the capital of USA.")

class England:
    def type(self):
        print("England is developed country.")
    def language(self):
        print("Peaple use English to communicate.")
    def capital(self):
        print("London is the capital of England.")

c = China()
u= USA()
e= England()
countries=(c, u, e)

for country in countries:
    print()
    country.capital()
    country.language()
    country.type()