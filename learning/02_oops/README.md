# 2. OOPS - modelling real things as classes and objects

> Status: Done - revision. The full lessons are in [`OOPS/`](../../OOPS/). Revise with the cheat sheet below, then solve `practice_problems.py`.

## Why it matters (real life)

Real software is about real things: customers, orders, payments, buses, books.
OOPS lets you write each of them as a class that keeps its own data safe and knows
its own actions. Every framework you will use for REST APIs and testing is built on
classes, so you will read and write them every day.

## Subdivisions

The lessons already exist. This table maps each subtopic to its lesson file.

| # | Subtopic | Real-life example | Key syntax | Lesson |
|---|----------|-------------------|------------|--------|
| 1 | Class and object | Cookie cutter and cookies | `class Dog:`, `d = Dog()` | [01_classes_and_objects.py](../../OOPS/01_classes_and_objects.py) |
| 2 | Constructor and `self` | Birth form filled at the hospital | `def __init__(self, name):` | [02_constructor_and_self.py](../../OOPS/02_constructor_and_self.py) |
| 3 | Class vs instance variables, `@classmethod`, `@staticmethod` | School name (shared) vs student name (own) | `cls`, `@classmethod`, `@staticmethod` | [03_class_variables_and_methods.py](../../OOPS/03_class_variables_and_methods.py) |
| 4 | Encapsulation | ATM keeps your money locked inside | `self._x`, `self.__x`, `@property` | [04_encapsulation.py](../../OOPS/04_encapsulation.py) |
| 5 | Inheritance | Child gets things from parents | `class Child(Parent):`, `super()` | [05_inheritance.py](../../OOPS/05_inheritance.py) |
| 6 | Polymorphism | Every animal "speaks" differently | same method name in many classes | [06_polymorphism.py](../../OOPS/06_polymorphism.py) |
| 7 | Abstraction | TV remote hides the circuits | `from abc import ABC, abstractmethod` | [07_abstraction.py](../../OOPS/07_abstraction.py) |
| 8 | Special (dunder) methods | Teaching your class to use `print`, `==`, `+` | `__str__`, `__eq__`, `__add__`, `__len__` | [08_special_methods.py](../../OOPS/08_special_methods.py) |
| 9 | Composition (HAS-A) | A car has an engine | an object stored inside another object | [09_composition.py](../../OOPS/09_composition.py) |
| 10 | Everything together | A small online shop | many classes working together | [ecommerce/](../../OOPS/ecommerce/) |

Your own OOPS work: `OOPS/oopstest1/`, `OOPS/ecommerceb2b/`.

## Syntax cheat sheet

### Class, object, `__init__`, `self`
```python
class Student:                         # class name in CapitalCase
    def __init__(self, name, marks):   # constructor: runs when the object is made
        self.name = name               # self = "this object"; attribute = what it HAS
        self.marks = marks

    def is_pass(self):                 # method = what it DOES
        return self.marks >= 35

s = Student("Priya", 82)               # create an object
s.name, s.is_pass()                    # "Priya", True
```

### Class variables, `@classmethod`, `@staticmethod`
```python
class Student:
    school = "Govt Hr Sec School"      # CLASS variable: shared by every student
    count = 0

    def __init__(self, name):
        self.name = name               # INSTANCE variable: each student's own
        Student.count += 1             # change the shared counter via the class

    @classmethod
    def from_text(cls, text):          # cls = the class itself; "alternative constructor"
        return cls(text.strip().title())

    @staticmethod
    def is_valid_marks(m):             # helper: needs neither self nor cls
        return 0 <= m <= 100
```

### Encapsulation
```python
class BankAccount:
    def __init__(self, balance):
        self._branch = "Madurai"       # _x  : "please don't touch" (convention)
        self.__balance = balance       # __x : private (name-mangled to _BankAccount__balance)

    @property
    def balance(self):                 # read it like an attribute: acc.balance
        return self.__balance

    def deposit(self, amount):         # the only way in: a method that checks rules
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.__balance += amount
# no @balance.setter  ->  acc.balance = 100 raises AttributeError (read-only)
```

### Inheritance and `super()`
```python
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def annual(self):
        return self.salary * 12

class Manager(Employee):               # Manager IS-A Employee
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary) # let the parent set name and salary
        self.bonus = bonus

    def annual(self):                  # OVERRIDE the parent's method
        return super().annual() + self.bonus

isinstance(Manager("Meena", 50000, 10000), Employee)   # True
```

### Polymorphism
```python
class Dog:
    def speak(self): return "Woof"
class Cat:
    def speak(self): return "Meow"

for animal in [Dog(), Cat()]:          # same call, different behaviour
    print(animal.speak())
```

### Abstraction
```python
from abc import ABC, abstractmethod

class Payment(ABC):                    # abstract class = a rule book
    @abstractmethod
    def pay(self, amount):             # every child MUST write this
        pass

class UPI(Payment):
    def pay(self, amount):
        return f"Paid Rs {amount} by UPI"

Payment()   # TypeError: can't instantiate abstract class
```

### Special (dunder) methods
```python
class Cart:
    def __init__(self):
        self.items = []
    def __str__(self):        return f"Cart with {len(self)} items"   # print(cart)
    def __len__(self):        return len(self.items)                 # len(cart)
    def __eq__(self, other):                                         # cart1 == cart2
        if not isinstance(other, Cart):
            return NotImplemented          # let Python handle other types (gives False)
        return self.items == other.items
    def __lt__(self, other):  return len(self) < len(other)         # cart1 < cart2, sorted()
    def __add__(self, other):                                        # cart1 + cart2
        new = Cart()
        new.items = self.items + other.items
        return new
```

### Composition (HAS-A)
```python
class Engine:
    def start(self): return "Engine started"

class Car:
    def __init__(self):
        self.engine = Engine()          # Car HAS-A Engine (object inside an object)
    def drive(self):
        return self.engine.start() + ", car moving"
```

### IS-A or HAS-A?
| Question | Answer | Use |
|----------|--------|-----|
| Is a Manager an Employee? | Yes | Inheritance |
| Is a Car an Engine? | No, a car HAS an engine | Composition |

## Practice

Copy the practice file into your own folder and solve it there (see
[../README.md](../README.md)):

```
mkdir learning/02_oops/my_solutions
copy learning/02_oops/practice_problems.py learning/02_oops/my_solutions/
python learning/02_oops/my_solutions/practice_problems.py
```

| # | Problem | Practises | Level |
|---|---------|-----------|-------|
| 1 | Mobile phone showroom | class, `__init__`, methods | Easy |
| 2 | Student report card | attributes, methods using attributes | Easy |
| 3 | Chai shop counter | class variables, `@classmethod`, `@staticmethod` | Easy |
| 4 | Bank account | encapsulation, `@property` | Medium |
| 5 | Employees and managers | inheritance, `super()`, overriding | Medium |
| 6 | OTP on many channels | polymorphism | Medium |
| 7 | Ride booking fares | abstraction with `abc` | Medium |
| 8 | Money in rupees and paise | `__str__`, `__eq__`, `__add__`, `__lt__`, `__mul__` | Hard |
| 9 | College library | composition, rules with `ValueError` | Hard |
| 10 | Shopping cart with coupons | everything together | Hard |

## Final projects

1. **Bus ticket booking** - `Bus`, `Passenger`, `Ticket`; limited seats; child,
   adult and senior tickets with different prices (inheritance + polymorphism);
   cancel a ticket and free the seat.
2. **Hospital token system** - `Patient`, `Doctor`, `Hospital`; each doctor has a
   queue of patients; emergency patients go to the front.
3. **Learning Shop models** - in `learning/shop_project/models.py` (your `OOPS/ecommerce/`
   stays as it is): `Product`, `Customer` and `Order` classes for the `learning_shop`
   tables, plus a `Coupon` abstract class with `FlatCoupon` and `PercentCoupon`. Read
   `OOPS/ecommerce/` and `OOPS/ecommerceb2b/` for ideas. This becomes the model layer
   for the REST API in topic 7.
