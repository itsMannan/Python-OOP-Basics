📘 Employee Class – Detailed Explanation

📌 Overview

This project demonstrates the basics of Object-Oriented Programming (OOP) in Python using a simple Employee class.
It shows how to:
	•	Create a class
	•	Use the special __init__ method
	•	Define attributes (first name, last name, pay, and email)
	•	Create methods inside a class
	•	Create objects (instances) from a class
	•	Access object attributes and methods
	•	Call class methods using both instance and class syntax

This file is useful for beginners learning how classes and objects work in Python.

⸻

🏗️ What the Code Does

### ✔ 1. Defines a class called Employee

This class stores information about an employee:
	•	first → First name
	•	last → Last name
	•	pay → Salary
	•	email → Automatically generated using first and last name

⸻

✔ 2. Uses the __init__ method

The __init__ method runs automatically whenever you create a new Employee object.

It initializes the object with the values you provide:

def __init__(self, first, last, pay):
    self.first = first
    self.last = last
    self.pay = pay
    self.email = first + '.' + last + '@email.com'

So if you create:

emp_1 = Employee("Abdul", "Mannan", 50000)

Python automatically sets:
	•	emp_1.first = "Abdul"
	•	emp_1.last = "Mannan"
	•	emp_1.pay = 50000
	•	emp_1.email = "Abdul.Mannan@email.com"

⸻

✔ 3. Defines a method fullName()

This method returns the full name of the employee:

def fullName(self):
    return f"{self.first} {self.last}"


⸻

✔ 4. Creates two employee objects (instances)

emp_1 = Employee('Abdul', 'Mannan', 50000)
emp_2 = Employee('Test', 'User', 60000)

These are instances of the Employee class.

⸻

✔ 5. Prints employee information

Examples:

print(emp_1.email)
print(emp_2.email)
print(emp_1.first)
print(emp_1.last)


⸻

✔ 6. Calls the fullName() method in two ways

(A) Using the object instance (recommended):

emp_1.fullName()
emp_2.fullName()

(B) Using the class name (less common but possible):

Employee.fullName(emp_1)
Employee.fullName(emp_2)

Both give the same result.

⸻

📝 Complete Code

class Employee:
    def __init__(self , first , last , pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.email = first + '.' + last +'@email.com'
        
    def fullName(self):
        return f"{self.first} {self.last}"
        

emp_1 = Employee('Abdul' , 'Mannan' , 50000)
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


⸻

📌 Example Output (Simplified)

Abdul.Mannan@email.com
Test.User@email.com

Abdul
Mannan
Test
User

Abdul Mannan
Test User

Abdul Mannan
Test User


⸻

🎯 Key Concepts Learned

✔ Class

A blueprint for creating objects.

✔ Instance

A real object created from the class.

✔ Attributes

Variables that belong to an object (e.g., first, last, email).

✔ Methods

Functions inside a class (e.g., fullName()).

✔ __init__

A special method that initializes object attributes.

⸻

📘 Additional Example

You can create more employees easily:

emp_3 = Employee("Ali", "Hassan", 45000)
print(emp_3.email)        # Ali.Hassan@email.com
print(emp_3.fullName())   # Ali Hassan


⸻

🏁 Conclusion

This simple project explains:
	•	How to define a class
	•	How to create objects
	•	How attributes are assigned
	•	How to call methods
	•	How __init__ works

It is a perfect introduction to object-oriented programming (OOP) in Python.

