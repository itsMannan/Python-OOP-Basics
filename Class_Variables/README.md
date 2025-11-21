📌 1. Introduction

This code defines an Employee class that represents an employee with a first name, last name, email, and pay.
It also uses class variables, instance variables, and methods to show how classes work in Python.

⸻

📌 2. Important Definitions

✅ Class

A class is a blueprint for creating objects.
Example: Employee is a class.

✅ Object / Instance

An object is created from a class.
Example: emp_1 and emp_2 are objects.

✅ Instance Variables

Variables that are unique for every object.
In this code:
	•	self.first
	•	self.last
	•	self.pay
	•	self.email

Each employee object has different values.

✅ Class Variables

Variables that are shared among all objects.
In this code:
	•	num_of_employees
	•	raise_amount

Every employee object can access these, and they have the same value (unless changed).

Example Difference:

Type	Example	Unique or Shared?
Instance Variable	name, pay	Unique for each employee
Class Variable	raise_amount	Same for all employees


⸻

📌 3. Code Explanation (Line by Line)

### 🧱 Class Definition

class Employee:
    num_of_employees = 0
    raise_amount = 1.04

	•	num_of_employees = counts how many employee objects have been created.
	•	raise_amount = the percentage by which salary will increase.

⸻

### 🧱 Constructor: init Method

def __init__(self, first, last, pay):
    self.first = first
    self.last = last
    self.pay = pay
    self.email = first + '.' + last + '@company.com'

    Employee.num_of_employees += 1

	•	This method runs automatically when an object is created.
	•	Creates instance variables (first, last, pay, email).
	•	Increases the employee count by 1.

⸻

### 🧱 fullName Method

def fullName(self):
    return f"{self.first} {self.last}"

Returns the employee’s full name.

⸻

### 🧱 apply_raise Method

def apply_raise(self):
    self.pay = int(self.pay * Employee.raise_amount)
    return self.pay

	•	Applies salary raise using the class variable raise_amount.
	•	Employee.raise_amount is used, but self.raise_amount also works.

⸻

📌 4. Creating Employee Objects

emp_1 = Employee('Abdul', 'Mannan', 50000)
emp_2 = Employee('Test', 'User', 60000)

Now two employees exist.

⸻

📌 5. Printing Values

print(emp_1.fullName())

Shows full name.

print(emp_1.pay)
print(Employee.apply_raise(emp_1))

Shows salary before raise and after raise.

⸻

📌 6. Understanding dict

print(emp_1.__dict__)

Displays all instance variables of emp_1.

print(Employee.__dict__)

Displays all class variables, methods, and attributes of the class.

⸻

📌 7. Changing Class Variable

Employee.raise_amount = 1.05

This changes the raise value for all employees.

⸻

📌 8. Overriding Class Variable for One Employee

emp_1.raise_amount = 1.06

Only emp_1 gets its own raise_amount.
Other employees still use class value (1.05).

⸻

📌 9. Final Output

At the end, the code prints:
	•	Updated raise amounts
	•	Instance dictionaries
	•	Final employee count (Employee.num_of_employees)

Total employees = 2

⸻

📌 10. Conclusion

This code teaches:
	•	Difference between class and instance variables
	•	How to create objects
	•	How constructors work
	•	How class-level values affect all objects
	•	How to override class variables per object

This is a great beginner-level example of understanding Object-Oriented Programming (OOP) in Python.
