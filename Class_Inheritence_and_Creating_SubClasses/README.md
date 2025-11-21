Table of Contents:
	1.	Overview￼
	2.	Key OOP Definitions￼
	3.	Files & Classes￼
	•	Employee
	•	Developer (inherits Employee)
	•	Manager (inherits Employee)
	4.	Detailed Line-by-Line Explanation￼
	5.	How To Run￼
	6.	Example Output￼
	7.	Design Notes & Concepts Demonstrated￼
	8.	Suggested Improvements & Extensions￼
	9.	Tests & Usage Examples￼
	10.	License￼

⸻

Overview

This example demonstrates classical single inheritance in Python. We define a base class Employee and two subclasses:
	•	Developer: a specialized Employee with a programming language attribute and a higher raise fraction.
	•	Manager: a specialized Employee who manages a list of employees and can add/remove/print them.

The code highlights class variables vs instance variables, method overriding, super(), and built-in inspection functions like isinstance() and issubclass().

⸻

Key OOP Definitions
	•	Class: A blueprint for creating objects (instances). Example: Employee.
	•	Instance (Object): A concrete occurrence of a class. Example: dev_3.
	•	Instance variable: Data stored separately for each instance (e.g., first, last, pay).
	•	Class variable: Data shared among all instances of the class (e.g., num_of_emp, raise_in_amount).
	•	Inheritance: Mechanism where a class (child/subclass) acquires attributes and methods from another class (parent/superclass).
	•	Method overriding: When a subclass provides its own version of a method or variable to change behavior (e.g., raise_in_amount in Developer).
	•	Polymorphism: Objects of different classes can be used interchangeably if they implement the same interface (e.g., fullName() works for Employee, Developer, and Manager).
	•	Encapsulation: Grouping data and methods that operate on the data inside a class.
	•	super(): A function to call methods from the superclass, used to initialize inherited parts.
	•	isinstance(obj, Class): Checks if obj is an instance of Class.
	•	issubclass(Sub, Super): Checks if Sub is a subclass of Super.

⸻

Files & Classes

Below is a high-level description of each class and its responsibilities.

Employee (base class)
	•	Class variables
	•	num_of_emp = 0 — counts how many Employee instances have been created (shared across class).
	•	raise_in_amount = 1.04 — default raise multiplier (4%).
	•	Instance variables (set in __init__)
	•	first, last, pay, email.
	•	Methods
	•	fullName(self): returns the full name string.
	•	amount_raise(self): applies the class-level raise_in_amount to self.pay and returns updated pay.
	•	Responsibilities
	•	Provide basic employee properties and behaviors.

Developer (subclass of Employee)
	•	Overrides
	•	raise_in_amount = 1.10 — developers get a higher raise (10%).
	•	Additional attribute
	•	prog_lang — programming language (e.g., 'Python').
	•	Constructor
	•	Uses super().__init__(...) to reuse Employee initialization.

Manager (subclass of Employee)
	•	Instance variable
	•	employees — list of employees managed by this manager. If no list is provided, initializes to an empty list (avoids mutable default argument using None).
	•	Methods
	•	add_emp(self, emp): adds emp to manager’s list (if not present).
	•	remove_emp(self, emp): removes emp if present.
	•	print_emps(self): prints each managed employee’s full name prefixed with -->.
	•	Responsibilities
	•	Manage a group of Employee objects and perform basic manager actions.

⸻

Detailed Line-by-Line Explanation

Below are the crucial parts of the code with plain explanations.

class Employee:
    num_of_emp = 0
    raise_in_amount = 1.04

	•	Defines class variables. num_of_emp will be incremented every time an Employee (or subclass that calls super().__init__) is created.

def __init__(self, first, last, pay):
    self.first = first
    self.last = last
    self.pay = pay
    self.email = first + '.' + last + '@company.com'
    Employee.num_of_emp += 1

	•	__init__ sets up instance data. Notice Employee.num_of_emp += 1 — this increments the shared counter on creation.

def fullName(self):
    return "{} {}".format(self.first , self.last)

	•	Returns a formatted full name.

def amount_raise(self):
    self.pay = int(self.pay * self.raise_in_amount)
    return self.pay

	•	Applies the raise. Note: self.raise_in_amount allows subclasses to override the raise amount.

⸻

Developer

class Developer(Employee):
    raise_in_amount = 1.10
    def __init__(self, first, last, pay, prog_lang):
        super().__init__(first, last, pay)
        self.prog_lang = prog_lang

	•	By subclassing Employee, Developer inherits its methods and variables.
	•	raise_in_amount is overridden — when amount_raise() uses self.raise_in_amount, it will use 1.10 for Developer instances.
	•	super().__init__(...) calls the Employee constructor to set first, last, pay, and increment num_of_emp.

⸻

Manager

class Manager(Employee):
    def __init__(self, first, last, pay, employees=None):
        super().__init__(first, last, pay)
        if employees is None:
            self.employees = []
        else:
            self.employees = employees

	•	The employees=None pattern prevents the common Python pitfall of using a mutable default argument like [].

Manager helper methods:

def add_emp(self, emp):
    if emp not in self.employees:
        self.employees.append(emp)

	•	Adds only if not already present.

def remove_emp(self, emp):
    if emp in self.employees:
        self.employees.remove(emp)

	•	Removes if present.

def print_emps(self):
    for emp in self.employees:
        print('-->', emp.fullName())

	•	Prints each employee’s full name using fullName() (demonstrates polymorphism and code reuse).

⸻

How To Run
	1.	Save the code into a file, e.g. inheritance_example.py.
	2.	Run from terminal:

python3 inheritance_example.py

(Make sure your system uses Python 3.)

No external libraries are required.

⸻

Example Output

When you run the provided script, you will see output similar to this (values depend on the exact sequence in your code):

Abdul.Mannan@company.com
Test.User@company.com


1.04
1.04
1.04


2

Abdul.Rafay@company.com
Python
Moiz.Amjad@company.com
Java
50000
55000


Sue.Smith@company.com
--> Abdul Rafay
--> Abdul Mannan
--> Moiz Amjad
--> Test User
True
True
False
True
True
False

Notes about the output:
	•	Employee.num_of_emp shows the number of Employee instances created before printing (2 initially, then developers/managers increase the count further).
	•	Developers have a customized raise_in_amount, so calling amount_raise() on dev_3 increases pay from 50000 to 55000 (10%).
	•	Manager.print_emps() prints the employees managed by mgr_1.
	•	isinstance() and issubclass() print boolean results showing relationships.

⸻

Design Notes & Concepts Demonstrated
	1.	Inheritance: Developer and Manager inherit from Employee, reusing behavior and data.
	2.	Overriding: Developer overrides raise_in_amount to change the effect of amount_raise().
	3.	super() usage: Keeps initialization consistent and maintainable, especially helpful with multiple inheritance (though this example is single inheritance).
	4.	Class vs Instance Variables:
	•	Class variable example: Employee.num_of_emp.
	•	Instance variable example: self.pay.
	•	Accessing self.raise_in_amount allows instance-level polymorphic behavior when subclasses override the name.
	5.	Avoiding Mutable Defaults: Use employees=None pattern to avoid shared lists between instances.
	6.	Type & Relationship Checks: isinstance() and issubclass() demonstrate runtime type checks.

⸻

Suggested Improvements & Extensions

Code quality / readability
	•	Use snake_case consistently for method names (e.g., full_name() instead of fullName()), following Python conventions (PEP8).
	•	Convert amount_raise to apply_raise or raise_salary for clearer intent.
	•	Add docstrings to classes and methods for automated help and documentation.

Functionality enhancements
	•	Add __repr__() methods for nicer interactive printing.
	•	Implement a to_dict() method to serialize an employee.
	•	Add email validation or auto-lowercasing: self.email = f"{first.lower()}.{last.lower()}@company.com".
	•	Add salary history or logging to keep track of raises.
	•	Protect sensitive attributes (e.g., use property getters/setters for pay to validate values).

Testing
	•	Add unit tests with unittest or pytest for:
	•	Creation of Employee, Developer, Manager.
	•	add_emp and remove_emp behaviors.
	•	amount_raise behavior for Employee vs Developer.
	•	num_of_emp increment behavior.

Type hints
	•	Add type hints for clarity:

def __init__(self, first: str, last: str, pay: int) -> None:
    ...



⸻

Tests & Usage Examples

Add this small block at the bottom of your file or in a separate test file to demonstrate typical usage and verify behaviors:

if __name__ == "__main__":
    dev = Developer('Ada', 'Lovelace', 70000, 'Python')
    emp = Employee('Alan', 'Turing', 65000)
    mgr = Manager('Grace', 'Hopper', 120000, [dev, emp])

    print(emp.email)                     # alan.turing@company.com
    print(dev.prog_lang)                 # Python
    print(dev.pay)                       # 70000
    dev.amount_raise()
    print(dev.pay)                       # 77000 (10% raise for Developer)

    mgr.print_emps()
    print(Employee.num_of_emp)           # how many employees created
    print(isinstance(mgr, Manager))      # True
    print(isinstance(mgr, Employee))     # True
    print(issubclass(Developer, Employee))  # True


⸻

Common Pitfalls & FAQ
	•	Q: Why use Employee.num_of_emp += 1 instead of self.num_of_emp += 1?
A: Using Employee.num_of_emp updates the class variable directly. self.num_of_emp += 1 would create an instance attribute named num_of_emp shadowing the class variable.
	•	Q: Why not use employees=[] as a default argument?
A: Default mutable arguments are shared across calls. Using None and setting an empty list inside the method prevents accidental sharing.
	•	Q: If Developer doesn’t define amount_raise, why does it get the overridden raise amount?
A: Because amount_raise uses self.raise_in_amount. When run on a Developer instance, attribute lookup finds raise_in_amount on the Developer class first (1.10).

⸻

License

This example is provided for educational purposes. Feel free to copy, modify, and use it. No warranty expressed or implied.

