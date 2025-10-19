#parent class
class Person (object):
    def __init__(self,name,idnumber):
        self.name = name
        self.idnumber = idnumber
    def display(self):
        print(self.name)
        print(self.idnumber)

#child class
class Employee(Person): 
    def __init__(self,name,idnumber,salalry,post):
        self.salary = salalry
        self.post = post

        #ivonking the parent class
        Person.__init__(self,name,idnumber)

a= Employee('John', 886012, 20000, 'Manager')
a.display()