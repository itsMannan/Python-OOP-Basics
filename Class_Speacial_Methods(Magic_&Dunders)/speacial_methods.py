"""Special Methods
Some people calls them magic methods
Now these speacial methods allow us to emulate(copy or reproduce) some built-in Behaviour within Python
and it's also how we implement operator overloading
"""
class Employee:
    raise_amt = 1.04
    
    def __init__(self, first, last, pay): #Most common Dunder init method while working with classes
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first + '.' + last + '@comapany.com'
        
    def fullName(self):
        return f"{self.first} {self.last}"
    
    def amount_raise(self):
        self.pay = int(self.pay * Employee.raise_amt)
        return self.pay
    
    def __repr__(self): #repr is meant to be an unambiguous(clear) representation of the object and should be used for debugging and looging and things like that
        return "Emplyee('{}' , {} , {})".format(self.first, self.last, self.pay)
        # here we are trying to return a string that we can use to recreate the object 
    
    
    def __str__(self): #str is meant to be more of readable representation of an object and is meant to be used as a display to the end user  
        #this is more arbitrary means based on random choice or personal whim
        return '{} - {}'.format(self.fullName(), self.email)
    
    def __add__(self, other): # Take self on left side of addition and other which will be on the right side 
        return self.pay + other.pay
        #this will return the combined salaries or total salary of Employees by adding them together
    
    def __len__(self):
        return len(self.fullName())
    
    
emp_1 = Employee('Abdul', 'Mannan', 50000)
emp_2 = Employee('Test', 'User', 60000)

# print(emp_1.amount_raise())

'''print(1 + 2)
print('a' + 'b')'''
# Both of print statements behaviours are different as we see in above print function one is adding 1+2 =3 and other is concatenating like 'a' + 'b' = ab

'''print(emp_1)''' # print vague(unclear) employee object and it would be nice if we could change this behaviour to print out something a little bit more user-friendly
#And that's what these speacial methods are gonna allow us to do, so by defining our own special methods we will we able to change some of this built in behaviour and operations

# These special methods are always surrounded by double underscores
# alot of people call these double underscores as "Dunder" 
# If you hear someone saying Dunder init it means init surrounded by double underscore(__init__)

print(repr(emp_1))
print(str(emp_1))
"""When running this repr and str what actually is happening in the background is that it's directly calling those speacial methods"""
print('\n')
#if we call them like this in below code it will work too
print(emp_1.__repr__())
print(emp_1.__str__())
# This above code repr and str are gonna help us to fix our problem of printing out vague(unclear) employee object when we printed out our employee instance here (print(emp_1))
# So these two speacial methods allow us to change how our objects are printed and displayed 

"""----------------"""
# There are also a lot of speacial methods for arithmetic
print(1 + 2) # in the background it is using dunder method called dunder add
# we can actually access this directly we use the integer object like this:
print(int.__add__(1, 2)) # this also gives us the same results

# strings use there own dunder add method
print(str.__add__('a' , 'b')) # strings dunder add actually concatenate these together as 'ab'

# we can also customize how addition works for our objects by creating that dunder add method
# so lets assume we wanted to calculate total salaries just by adding employees together
print(emp_1 + emp_2)

# if we don't have that dunder add method which we created on our own then it will print something like this
"""
Traceback (most recent call last):
  File "/Users/m1-pro/Documents/Python(OOP)/Class_Speacial_Methods(Magic_&Dunders)/speacial_methods.py", line 73, in <module>
    print(emp_1 + emp_2)
          ~~~~~~^~~~~~~
TypeError: unsupported operand type(s) for +: 'Employee' and 'Employee'
"""
# this error means it don't know how to add these employees together

'''----------'''
#len which is used to check the length of words,lists,etc is also created by a dunder method
# for Example we do do
print(len('test')) # prints out the string with 4 character long

# but same work can be done by this special dunder len method too
print(str.__len__('test'))



print(len(emp_1))