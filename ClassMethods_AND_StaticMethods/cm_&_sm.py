"""Difference Between Regular Methods , Class Methods , Static Methods
Regular methods in a class automatically take the instances as the first argument and by convention we were calling this 'self' so if the 
regular method automatically takes in the instance as the first argument then how can we change this so that it instead automatically takes the class as the first argument to use that
we were going to use Class methods and to turn a regular method into a class method, it's as easy as adding
deorater to the top called class method

"""

class Employee:
    num_of_employees = 0 # class variable
    raise_amount = 1.04 # class variable
    def __init__(self , first , last ,pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first + '.' + last + '@company.com'
        
        Employee.num_of_employees += 1
        
    def fullName(self):
        return f'{self.first} {self.last}'
    
    def apply_raises(self):
        return int(self.pay * Employee.raise_amount)
    
    @classmethod # in this we are working with class instead of instances in this we are setting that class variable raise amount equal to the amount we passed in ( Employee.set_raise_amount(1.05)which is 5% )
    def set_raise_amt(cls , amount):
        cls.raise_amount = amount
        # it works same as if we use Employee.raise_amount = 1.05
        # but now use this class method to do that instead
        # class methods can be run from instances as well but that doesn't really make a lot of sense 
    
    @classmethod # This is called class methods used as alternative constructor 
    def from_string(cls , emp_str):
        first , last , pay = emp_str.split('-')
        return cls(first, last, pay)
    
    @staticmethod
    def is_workday(day):
        # In python we these weekday methods where monday = 0 and sunday = 6 and all the other dates in between
        if day.weekday() == 5 or day.weekday() == 6:
            return False
        return True
        
print(Employee.num_of_employees)

emp_1 = Employee('Abdul' , 'Mannan' , 50000)
emp_2 = Employee('Ali' , 'Mughal' , 60000)
emp_3 = Employee('Arslan' , 'Khalid' , 90000)

print(emp_1.fullName())
print(emp_2.fullName())
print(emp_3.fullName())

print(Employee.fullName(emp_1))
print(Employee.fullName(emp_2))
print(Employee.fullName(emp_3))


print(emp_1.apply_raises())
print(emp_2.apply_raises())
print(emp_3.apply_raises())

print(emp_1.raise_amount)
print(emp_2.raise_amount)
print(emp_3.raise_amount)

print(Employee.raise_amount)
print(Employee.num_of_employees)


# emp_1.set_raise_amt(1.05) this works too
Employee.set_raise_amt(1.05)
print(emp_1.raise_amount) 
print(emp_2.raise_amount)
print(emp_3.raise_amount)

print(Employee.raise_amount)

"""Class Methods use as alternative constructors so what does that means is this that you can you these class methods in order to provide multiple way of creating our objects for example:
We had someone who is using our employee class and they said: hey I have these specific use cases where I am getting employee information in the form of a string that is seperated by hyphens and 
I'm constantly needing to parse the string before i create new empolyees so is there a way to just pass in a string and create an employee from that' 
so let's see exactly what this problem would look like
"""

emp_str_1 = 'John-Doe-70000' # here we have first_name = John , Last_name = Doe , Pay = 70000
emp_str_2 = 'Steve-Smith-30000'
emp_str_3 = 'Jane-Doe-90000'

# To create a new Employee from this string first I have to split this string on the (-)hyphens and then we'd have our first name , last name and our pay, and then based on those values we would be able to create a new employee by passing in those values and that would run our __init__ method
print('\n')
first, last, pay = emp_str_1.split("-") # here splitting the string in first name , last name , and pay
"""new_emp_1 = Employee(first, last, pay)""" # here we are creating new Empolyee just like we did in above code out of those values we parse from the string and this works
new_emp_1 = Employee.from_string(emp_str_1)

print(new_emp_1.email)
print(new_emp_1.pay)


"""Static methods does not pass anything automatically, they don't pass the instance or the class , they behave like regular functions except we include them in our classes
because they have some logical connection with the class"""

print('\n')
print('\n')

import datetime
'''my_date = datetime.date(2025 , 7 , 12)''' # print false
my_date = datetime.date(2025 , 11 , 20) # print True (Year , Month , date)
print(Employee.is_workday(my_date))