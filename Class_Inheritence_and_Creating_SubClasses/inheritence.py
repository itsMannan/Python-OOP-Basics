"""Inheritence allows us to inherit attributes and methods from the parent class"""

class Employee:
    num_of_emp = 0
    raise_in_amount = 1.04
    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first + '.' + last + '@company.com'
        
        Employee.num_of_emp += 1
    
    def fullName(self):
        return "{} {}".format(self.first , self.last)
    
    def amount_raise(self):
        self.pay = int(self.pay * self.raise_in_amount)
        return self.pay
    

class Developer(Employee): # The Developer class already have the attributes and methods of our Employee (parent) class
    raise_in_amount = 1.10
    def __init__(self, first, last, pay, prog_lang):
        super().__init__(first, last, pay) # super().__init__ is goinig to pass our [first , last & pay to our Employees init method and let those class handle those arguments]
        # there are multiple ways of doing this one is this below
        '''Employee.__init__(self , first , last, pay)''' #both of these methods for calling init will work
        self.prog_lang = prog_lang
        # But we use super() because with single inheritence like we are using here it's a little bit more maintainable but it's really necessary once you start using multiple inheritance
    
class Manager(Employee):
    
    def __init__(self, first, last, pay, employees=None):
        super().__init__(first, last, pay)
        if employees is None:
            self.employees = []
        else:
            self.employees = employees
            
    def add_emp(self, emp):
        if emp  not in self.employees:
            self.employees.append(emp)
            
    def remove_emp(self, emp):
        if emp in self.employees:
            self.employees.remove(emp)
    
    def print_emps(self):
        for emp in self.employees:
            print('-->', emp.fullName())
            
dev_1 = Employee('Abdul' , 'Mannan' , 50000)
dev_2 = Employee('Test' , 'User' , 60000)
    
print(dev_1.email)
print(dev_2.email)
print('\n')
print(Employee.raise_in_amount)
print(dev_1.raise_in_amount)
print(dev_2.raise_in_amount)
print('\n')
print(Employee.num_of_emp)

dev_3 = Developer('Abdul' , 'Rafay' , 50000 , 'Python')
dev_4 = Developer('Moiz' , 'Amjad' , 60000 , 'Java')

print('\n')
print(dev_3.email)
print(dev_3.prog_lang)
print(dev_4.email)
print(dev_4.prog_lang)

"""print(help(Developer))"""

# Every Class in Python inherits from this builqtins.object

print(dev_3.pay)
dev_3.amount_raise()
print(dev_3.pay)


"""print(dev_1.pay)
dev_1.amount_raise()
print(dev_1.pay)"""
print('\n')
mgr_1 = Manager('Sue' , 'Smith' , 90000 , [dev_3 , dev_1 ,dev_4])
print(mgr_1.email)

mgr_1.add_emp(dev_2)
mgr_1.remove_emp(dev_3)
mgr_1.print_emps()

# Python has these two built-in functions called is instance and is subclass

print(isinstance(mgr_1 , Manager)) # this will tell us if an object is an instance of a class
# checking is mgr_1 is instance of Manager Class and it will return True

# To check if mgr_1 is instance of Employee class
print(isinstance(mgr_1 , Employee)) # this is also True

# To check if mgr_1 is instance of Developer Class
print(isinstance(mgr_1, Developer)) # this will return False
"""This returns False because even though developer and manager both inherit from Employee Class (parent)
they are not part of each others inheritence"""

print(issubclass(Developer , Employee)) # This will tell us if a class is a subclass of other
#This will returns True

print(issubclass(Manager , Employee)) # This will also return True

print(issubclass(Manager , Developer)) # This will returns False

