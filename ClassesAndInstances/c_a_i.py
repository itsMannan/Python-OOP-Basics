class Employee:
    def __init__(self , first , last , pay): #speacial __init__ method {This of this as an instructor}
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first + '.' + last +'@email.com'
        
    def fullName(self):
        return f"{self.first} {self.last}"
        # return "{} {}".foramt(self.first , self.last)
        

emp_1 =Employee('Abdul' , 'Mannan' , 50000)
emp_2 = Employee('Test' , 'User' , 60000)
print(emp_1)
print(emp_2)

print(emp_1.email)
print(emp_2.email)

print(emp_1.first)
print(emp_1.last)
print(emp_2.first)
print(emp_2.last)


print(emp_1.fullName())
print(emp_2.fullName())

print(Employee.fullName(emp_1))
print(Employee.fullName(emp_2))



"""print(emp_1)
print(emp_2)

emp_1.first = 'Abdul'
emp_1.last = 'Mannan'
emp_1.email = 'abdul.mannan@company.com'
emp_1.pay = 50000

emp_2.first = 'Test'
emp_2.last = 'User'
emp_2.email = 'Test.User@company.com'
emp_2.pay = 60000

print(emp_1.email)
print(emp_2.email)"""