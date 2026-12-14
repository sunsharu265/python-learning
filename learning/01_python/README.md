# 1. Python - the language you write every program in

> Status: Done - revision. Read the cheat sheet, then solve `practice_problems.py` until you score 10/10.

## Why it matters (real life)

Python is the tool for everything that comes next: OOPS, DSA, MySQL scripts, HTTP
clients, REST APIs and tests are all written in it. If the basics are strong, every
later topic feels easy. If they are weak, every later topic feels hard.

## Subdivisions

| # | Subtopic | Real-life example | Key syntax |
|---|----------|-------------------|------------|
| 1 | Variables and data types | Labelled boxes in a kitchen: rice box, sugar box | `x = 10`, `int`, `float`, `str`, `bool`, `type()` |
| 2 | Operators | A calculator and a weighing scale | `+ - * / // % **`, `== != < >`, `and or not` |
| 3 | Strings | A name written on a train ticket | `s.upper()`, `s.split()`, `s[0:3]`, f-strings |
| 4 | Lists and tuples | A shopping list (changes) vs your date of birth (fixed) | `[1, 2]`, `.append()`, `(1, 2)` |
| 5 | Sets | Guest list for a wedding - no name twice | `{1, 2}`, `a & b`, `a \| b`, `a - b` |
| 6 | Dictionaries | A phone contact list: name -> number | `{"k": v}`, `d["k"]`, `.get()`, `.items()` |
| 7 | if / elif / else | Traffic signal: red stop, yellow wait, green go | `if x > 0:` ... `elif` ... `else` |
| 8 | Loops | Counting notes at a bank counter | `for x in items:`, `while cond:`, `break`, `continue` |
| 9 | Functions | A mixer grinder: put in input, get output | `def f(a, b=2):`, `return`, `*args`, `**kwargs` |
| 10 | Error handling | An airbag: the car does not stop working after a bump | `try` / `except` / `finally`, `raise` |
| 11 | File handling | Writing in a notebook and reading it later | `with open("f.txt") as f:` |
| 12 | Modules and imports | Borrowing a tool from a neighbour instead of making it | `import math`, `from random import randint` |
| 13 | Comprehensions | One-line shopping list: "all fruits under Rs 50" | `[x for x in xs if x > 0]`, `{k: v for ...}` |

Your earlier practice files for these: `basics.py`, `strings.py`, `controlFlow.py`,
`functions.py`, `hotelBillingEx.py` (repo root).

## Syntax cheat sheet

### Variables, data types, operators
```python
age = 25                  # int   - whole number
price = 49.5              # float - decimal number
name = "Priya"            # str   - text
is_member = True          # bool  - True or False
print(type(price))        # <class 'float'>
int("42"), float("3.5"), str(10)   # convert between types

7 / 2    # 3.5  normal division (always float)
7 // 2   # 3    floor division (drops the decimal)
7 % 2    # 1    remainder (useful for "is it even?")
2 ** 3   # 8    power
x += 5   # same as x = x + 5
age >= 18 and is_member   # comparison + logic -> True / False
```

### Strings
```python
s = "  Hello, Chennai  "
s.strip()               # "Hello, Chennai"  remove spaces at both ends
s.lower(), s.upper()    # change case
s.replace("Chennai", "Madurai")
"a,b,c".split(",")      # ["a", "b", "c"]  text -> list
"-".join(["a", "b"])    # "a-b"            list -> text
s[2:7]                  # slice: from index 2 up to (not including) 7
"98".isdigit()          # True  - only digits?
s.startswith("  H")     # True
f"{name} is {age}"      # f-string: put variables inside text
len(s)                  # number of characters
```

### Lists and tuples
```python
cart = ["milk", "bread"]      # list: can change
cart.append("eggs")           # add at end
cart.insert(0, "rice")        # add at index 0
cart.remove("bread")          # remove by value
last = cart.pop()             # remove and return the last item
cart[0], cart[-1]             # first item, last item
cart[1:3]                     # slice
len(cart), "milk" in cart     # size, membership
sorted(cart), cart.sort()     # new sorted list / sort in place
point = (10, 20)              # tuple: cannot change
x, y = point                  # unpacking
```

### Sets
```python
a = {"Arun", "Priya", "Meena"}
b = {"Priya", "Ravi"}
a & b        # {"Priya"}                    in both (intersection)
a | b        # all names, no duplicates     (union)
a - b        # {"Arun", "Meena"}            only in a (difference)
a.add("Ravi"); a.discard("Arun")
set([1, 1, 2])   # {1, 2}  quick way to remove duplicates
```

### Dictionaries
```python
phone = {"Arun": "98400", "Priya": "99620"}
phone["Meena"] = "90030"          # add or update
phone.get("Ravi", "not found")    # safe read with a default
del phone["Arun"]                 # delete a key
for name, number in phone.items():   # loop over pairs
    print(name, number)
phone.keys(), phone.values()
counts = {}
counts["tea"] = counts.get("tea", 0) + 1   # counting pattern
```

### if / elif / else
```python
if marks >= 90:
    grade = "A"
elif marks >= 75:
    grade = "B"
else:
    grade = "C"
status = "adult" if age >= 18 else "minor"   # one-line if
```

### Loops
```python
for item in cart:              # loop over a list
    print(item)
for i in range(1, 6):          # 1, 2, 3, 4, 5
    print(i)
for i, item in enumerate(cart):    # index and value together
    print(i, item)
while balance > 0:             # repeat while the condition is True
    balance -= 100
for n in numbers:
    if n < 0:
        continue               # skip this one, go to the next
    if n == 0:
        break                  # stop the loop completely
```

### Functions
```python
def greet(name, greeting="Hello"):     # greeting has a default value
    return f"{greeting}, {name}!"

greet("Arun")                          # "Hello, Arun!"
greet("Arun", greeting="Vanakkam")     # keyword argument

def total(*amounts):                   # *args  -> tuple of any number of values
    return sum(amounts)
total(10, 20, 30)                      # 60

def profile(**details):                # **kwargs -> dict of named values
    return details
profile(name="Priya", city="Madurai")  # {"name": "Priya", "city": "Madurai"}
```

### Error handling
```python
try:
    amount = int(input("Amount: "))
    per_head = amount // people
except ValueError:
    print("Please type a number")      # runs when int() fails
except ZeroDivisionError:
    print("People cannot be 0")
else:
    print("Each pays", per_head)       # runs only if no error
finally:
    print("Done")                      # runs always

if amount < 0:
    raise ValueError("amount cannot be negative")   # create your own error
```

### File handling
```python
with open("expenses.txt", "w") as f:        # "w" write (overwrites), "a" append
    f.write("Groceries,450\n")

with open("expenses.txt") as f:             # default mode "r" = read
    for line in f:                          # one line at a time
        category, amount = line.strip().split(",")
# "with" closes the file for you, even if an error happens
```

### Modules and imports
```python
import math
math.sqrt(16), math.ceil(4.2)      # 4.0, 5
from random import randint
randint(1, 6)                      # dice roll
import datetime as dt
dt.date.today()
# your own file helper.py in the same folder:  from helper import my_function
```

### Comprehensions
```python
prices = [40, 120, 25, 300]
cheap = [p for p in prices if p < 100]          # [40, 25]
with_gst = [p * 105 // 100 for p in prices]     # change every item
squares = {n: n * n for n in range(1, 4)}       # {1: 1, 2: 4, 3: 9}
names = {"arun", "priya"}
upper = {n.upper() for n in names}              # set comprehension
```

## Practice

Copy the practice file into your own folder and solve it there (see
[../README.md](../README.md)):

```
mkdir learning/01_python/my_solutions
copy learning/01_python/practice_problems.py learning/01_python/my_solutions/
python learning/01_python/my_solutions/practice_problems.py
```

| # | Problem | Practises | Level |
|---|---------|-----------|-------|
| 1 | Electricity bill | if / elif / else | Easy |
| 2 | Mobile number check | strings | Easy |
| 3 | Wedding guest list | sets | Easy |
| 4 | Split the restaurant bill | `*args`, keyword arguments, `raise` | Easy |
| 5 | Swiggy cart total | lists of tuples, loops | Medium |
| 6 | WhatsApp word count | dictionaries, strings | Medium |
| 7 | Attendance shortage | while loop, default arguments | Medium |
| 8 | ATM cash withdrawal | loops, `//` and `%`, `raise` | Medium |
| 9 | Marks from a messy register | try / except, comprehensions | Medium |
| 10 | Monthly expense report | file handling, dictionaries | Hard |

## Final projects

1. **Hotel billing v2** - rewrite `hotelBillingEx.py` so the menu lives in a
   dictionary, the bill is saved to `bill_<date>.txt`, and wrong input (letters,
   unknown item numbers) never crashes the program.
2. **Personal expense tracker** - a menu-driven program: add an expense, list all,
   show the total per category, save to and load from a CSV file.
3. **Quiz game** - questions stored in a list of dictionaries, random order with
   `random.shuffle`, score shown at the end, high score saved to a file.
