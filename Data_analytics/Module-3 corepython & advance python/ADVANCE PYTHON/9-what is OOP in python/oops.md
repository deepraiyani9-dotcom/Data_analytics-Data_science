# what is oops in python ?

OOP stands for Object-Oriented Programming. It is a programming style that organizes code into objects. An object represents a real-world entity and combines data (attributes) with behavior (methods).

# Basic concepts

1. **Class:** A blueprint used to create objects.
2. **Object:** An instance of a class.
3. **Attribute:** A variable that belongs to an object or class.
4. **Method:** A function that belongs to a class.
5. **Encapsulation:** Hiding internal data and exposing it through methods.
6. **Inheritance:** Creating a new class from an existing class.
7. **Polymorphism:** Using the same method name to perform different actions.
8. **Abstraction:** Showing only essential information and hiding implementation details.

# Example

```python
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_details(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")


# Create an object of the Student class
student1 = Student("Rahul", 20)
student1.display_details()
```

**Output:**

```text
Name: Rahul
Age: 20
```