""" Decoraters
this allow us to give our class attributes 
-> Getter
-> Setter
-> Deleters
Decoraters allows us to define a method but we access it like an attribute
"""

class Employee:
    def __init__(self, first, last):
        self.first = first
        self.last = last
        # self.email = first + '.' + last + '@company.com'
    @property    
    def fullName(self):
        return f"{self.first} {self.last}"
    
    @fullName.setter
    def fullName(self, name):
        first, last = name.split(' ')
        self.first =first
        self.last = last
        
    @fullName.deleter
    def fullName(self):
        print('Delete Name!')
        self.first = None
        self.last = None
    
    @property
    def email(self): 
        return f"{self.first}.{self.last}@company.com"
    
emp_1 = Employee('John', 'Smith')
"""Setter"""
emp_1.first = 'Jim'
print(emp_1.first)
# print(emp_1.email()) # just to show that ho change the current first or last names but this is not what we want, to change this we need to add @property above the email method
print(emp_1.email)
# print(emp_1.fullName())
print(emp_1.fullName)

print('\n')

emp_1.fullName = 'Abdul Mannan'
print(emp_1.first)
print(emp_1.email)
print(emp_1.fullName)

"""--------------"""

"""Deleter"""
# Let's assume if we want to delete the full name of our employee
del emp_1.fullName