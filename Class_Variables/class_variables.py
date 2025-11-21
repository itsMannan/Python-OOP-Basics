""" Class Variables are Variables that are shared among all instances of a class So while instance variables can be unique for each instance like
our names and email and pay, class variables should be the same for each instance """

class Employee:
    num_of_employees = 0
    raise_amount = 1.04
    def __init__(self , first , last , pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first + '.' + last + '@company.com'
        
        Employee.num_of_employees += 1
        
    def fullName(self):
        return f'{self.first} {self.last}'
    
    def apply_raise(self):
        self.pay = int(self.pay * Employee.raise_amount) # When we create a class variable we need to access them through the class itself or an instance of the class
        # Or I can also do [ int( self.pay * self.raise_amount )] both methods are right
        return self.pay
    

print(Employee.num_of_employees)

emp_1 = Employee('Abdul' , 'Mannan' , 50000)
emp_2 = Employee('Test' , 'User' , 60000) 

print(emp_1.fullName())

print(emp_1.pay)
print(Employee.apply_raise(emp_1))

# print(emp_1.raise_amount)
# print(Employee.raise_amount)
        
# print(emp_2.raise_amount)
print(emp_1.__dict__)

print(Employee.__dict__)

Employee.raise_amount = 1.05

print(emp_1.raise_amount)
print(Employee.raise_amount)
        
print(emp_2.raise_amount)

print('\n')
emp_1.raise_amount=1.06

print(emp_1.__dict__)
print(emp_1.raise_amount)
print(Employee.raise_amount)
        
print(emp_2.raise_amount)

print('\n')

print(Employee.num_of_employees)