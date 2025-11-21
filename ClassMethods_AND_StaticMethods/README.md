📘 Table of Contents
	•	Overview￼
	•	Key Concepts￼
	•	Instance Variables￼
	•	Class Variables￼
	•	Method Types￼
	•	Regular (Instance) Methods￼
	•	Class Methods￼
	•	Class Methods as Alternative Constructors￼
	•	Static Methods￼
	•	Code Walkthrough￼
	•	Class Definition￼
	•	Instance Creation & Usage￼
	•	Using Class Methods￼
	•	Using Static Methods￼
	•	Execution Output￼
	•	Why This Design Matters￼
	•	Summary Diagram￼
	•	Conclusion￼

⸻

Overview

This repository contains a detailed Python implementation of an Employee class that demonstrates core object-oriented programming concepts in Python:
	•	Instance vs. class variables
	•	Instance (regular) methods
	•	Class methods (@classmethod)
	•	Static methods (@staticmethod)
	•	Alternative constructors through class methods
	•	Practical use cases and real-world application patterns

This repository is intended as a clean, production-quality example, suitable for beginners learning OOP and advanced developers reviewing Python method design patterns.

⸻

Key Concepts

⸻

🧩 Instance Variables

Instance variables are attributes unique to each object of a class.

Defined inside __init__:

self.first = first
self.last = last
self.pay = pay
self.email = first + '.' + last + '@company.com'

✔ Stored separately for each instance
✔ Modified per object
✔ Typically used to store attributes like names, salaries, emails, etc.

⸻

🧱 Class Variables

Class variables are attributes shared across all instances of a class.

num_of_employees = 0
raise_amount = 1.04

✔ Shared among all created employees
✔ Useful for data that should remain consistent across instances
✔ Changing them affects every instance unless overridden at object level

Example: tracking total employees created.

⸻

Method Types

⸻

🔵 Regular (Instance) Methods

Regular methods automatically receive the instance as the first argument (conventionally named self).

def fullName(self):
    return f'{self.first} {self.last}'

Capabilities:
	•	Access instance variables
	•	Access class variables
	•	Modify instance-specific state

Internally when calling:

emp_1.fullName()

Python converts it to:

Employee.fullName(emp_1)


⸻

🟣 Class Methods

Class methods automatically receive the class itself as the first argument (cls).

@classmethod
def set_raise_amt(cls, amount):
    cls.raise_amount = amount

Capabilities:
	•	Modify class variables
	•	Provide alternative constructors
	•	Useful for operations that apply to the class as a whole

Example usage:

Employee.set_raise_amt(1.05)

This updates the raise amount for all employees.

⸻

🟡 Class Methods as Alternative Constructors

A powerful OOP technique that allows creating objects in multiple standardized formats.

When data arrives in structured strings like:

"John-Doe-70000"

We create a cleaner factory method:

@classmethod
def from_string(cls, emp_str):
    first, last, pay = emp_str.split('-')
    return cls(first, last, pay)

Usage:

emp_1 = Employee.from_string("John-Doe-70000")

Benefits:
	•	Centralizes parsing logic
	•	Avoids duplication
	•	Provides multiple creation interfaces
	•	Industry-standard practice (seen in Django, SQLAlchemy, etc.)

⸻

🔴 Static Methods

Static methods do not receive self or cls automatically.

They behave like plain functions but live inside the class because they have logical relevance.

@staticmethod
def is_workday(day):
    return day.weekday() not in (5, 6)

Used when:
	•	No instance or class data is needed
	•	Function belongs conceptually to the class (e.g., workday logic)

Usage:

Employee.is_workday(my_date)


⸻

Code Walkthrough

⸻

📌 Class Definition

class Employee:
    num_of_employees = 0
    raise_amount = 1.04

    def __init__(self, first, last, pay):
        ...

Key Responsibilities:
	•	Store employee data
	•	Track total employees created
	•	Provide utilities for names, raises, and creation patterns

⸻

📌 Instance Creation & Usage

emp_1 = Employee('Abdul', 'Mannan', 50000)
emp_2 = Employee('Ali', 'Mughal', 60000)

Each creation triggers:

Employee.num_of_employees += 1

Calling instance methods:

emp_1.fullName()

Equivalent to:

Employee.fullName(emp_1)


⸻

📌 Using Class Methods

Set raise amount globally:

Employee.set_raise_amt(1.05)

Create employees from strings:

emp = Employee.from_string("John-Doe-70000")


⸻

📌 Using Static Methods

import datetime
date = datetime.date(2025, 11, 20)
Employee.is_workday(date)


⸻

Why This Design Matters

This design follows Python’s best practices for OOP:

✔ Clean separation of concerns

Instance methods → operate on objects
Class methods → operate on class-wide state
Static methods → general-purpose utilities

✔ Extensibility
	•	Adding new constructors is easy
	•	Parsing formats can be extended
	•	Class-wide behavior remains consistent

✔ Scalability

Used in large frameworks like:
	•	Django ORM
	•	FastAPI models
	•	SQLAlchemy models

⸻

Summary Diagram

                     ┌──────────────────────────┐
                     │        Employee           │
                     ├──────────────────────────┤
                     │ Class Variables           │
                     │  - num_of_employees       │
                     │  - raise_amount           │
                     ├──────────────────────────┤
                     │ Instance Variables        │
                     │  - first                  │
                     │  - last                   │
                     │  - pay                    │
                     │  - email                  │
                     ├──────────────────────────┤
                     │ Methods                   │
                     │  fullName(self)           │  → Instance Method
                     │  apply_raises(self)        │  → Instance Method
                     │  set_raise_amt(cls)        │  → Class Method
                     │  from_string(cls, str)     │  → Class Constructor
                     │  is_workday(day)           │  → Static Method
                     └──────────────────────────┘


⸻

Conclusion

This repository demonstrates how Python elegantly handles object-oriented programming through:
	•	Instance methods
	•	Class methods
	•	Static methods
	•	Alternative constructors
	•	Class vs. instance variables

