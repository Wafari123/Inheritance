#import necessary packages
from abc import ABC, abstractmethod
#create a base class
class Animal(ABC):
    #abstract method
    #should be implemented by all subclasses
    def move(self):
        pass

#subclasses 
class Human(Animal):
    def move(self):
        print("I can walk and run")