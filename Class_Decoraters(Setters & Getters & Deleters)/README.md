Python Class Decorators – Getter, Setter, and Deleter

This project demonstrates how to use decorators (@property, @<prop>.setter, and @<prop>.deleter) inside a Python class to:
	•	Create computed attributes
	•	Control attribute access
	•	Update attributes in a clean way
	•	Delete attributes safely

It shows how decorators allow methods to be accessed like attributes, creating cleaner and more Pythonic code.

⸻

📌 Key Concepts Covered

✔ @property

Turns a method into an attribute-like getter.

✔ @<property>.setter

Allows controlled modification of a property.

✔ @<property>.deleter

Allows defining custom deletion logic for a property.

These tools let us control how data inside the class is accessed and updated — without exposing internal implementation.

⸻

📦 The Employee Class (With Decorators)

class Employee:
    def __init__(self, first, last):
        self.first = first
        self.last = last

    @property    
    def fullName(self):
        return f"{self.first} {self.last}"
    
    @fullName.setter
    def fullName(self, name):
        first, last = name.split(' ')
        self.first = first
        self.last = last
        
    @fullName.deleter
    def fullName(self):
        print('Delete Name!')
        self.first = None
        self.last = None
    
    @property
    def email(self): 
        return f"{self.first}.{self.last}@company.com"


⸻

📝 Explanation of Code

1. Initializing the Employee

emp_1 = Employee('John', 'Smith')

The object starts with:
	•	first = John
	•	last = Smith

⸻

2. Getter Method Using @property

fullName Getter

@property
def fullName(self):
    return f"{self.first} {self.last}"

Now instead of writing:

emp_1.fullName()

We simply write:

emp_1.fullName


⸻

email Getter

@property
def email(self):
    return f"{self.first}.{self.last}@company.com"

This also behaves like a dynamic attribute:

emp_1.email   # Returns updated email automatically


⸻

3. Setter: Updating fullName

Setter allows updating first and last using one line:

emp_1.fullName = 'Abdul Mannan'

Behind the scenes:

@fullName.setter
def fullName(self, name):
    first, last = name.split(' ')
    self.first = first
    self.last = last

So after setting:
	•	emp_1.first = "Abdul"
	•	emp_1.last = "Mannan"
	•	Email updates automatically: Abdul.Mannan@company.com
	•	emp_1.fullName → Abdul Mannan

⸻

4. Deleter: Deleting a Property

del emp_1.fullName

This triggers:

@fullName.deleter
def fullName(self):
    print('Delete Name!')
    self.first = None
    self.last = None

This safely wipes the name while printing a message.

⸻

🔍 Program Output Breakdown

After modifying the first name

emp_1.first = 'Jim'
print(emp_1.first)      # Jim
print(emp_1.email)      # Jim.Smith@company.com
print(emp_1.fullName)   # Jim Smith

Because email is a property, it always shows the updated values.

⸻

Using Setter

emp_1.fullName = 'Abdul Mannan'

emp_1.first      # Abdul
emp_1.email      # Abdul.Mannan@company.com
emp_1.fullName   # Abdul Mannan


⸻

Using Deleter

del emp_1.fullName

Output:

Delete Name!

Now:
	•	first = None
	•	last = None
	•	email = None.None@company.com

⸻

🚀 Why Use Decorators in Classes?

✔ Cleaner and more readable code

Instead of calling getter methods like:

emp_1.get_full_name()

You simply write:

emp_1.fullName

✔ Automatic updates

When attributes change, related properties update automatically — no need for manual recalculation.

✔ Controlled attribute access

You can validate, modify, or block updates through setter methods.

✔ Custom deletion

Useful when removing sensitive data or resetting objects.

⸻

📚 Summary

Decorators in Python classes:

Decorator	Purpose
@property	Create getter (read-only attribute-style access)
@<prop>.setter	Allow controlled attribute updates
@<prop>.deleter	Define custom delete behavior

This makes object management cleaner and more professional.
