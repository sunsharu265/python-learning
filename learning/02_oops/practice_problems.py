"""
OOPS - PRACTICE PROBLEMS (revision)
===================================

Ten real-life problems, easy to hard. Each one is a class (or a few classes)
for you to complete. The lessons for each idea are in the OOPS/ folder.

HOW TO USE
----------
1. Copy this file into your own folder (do not solve it here, keep this one clean):
       mkdir learning/02_oops/my_solutions
       copy learning/02_oops/practice_problems.py learning/02_oops/my_solutions/
2. Open YOUR copy. In each method, delete the line
       raise NotImplementedError
   and write your code. You may add extra helper methods if you like.
3. Run your copy:
       python learning/02_oops/my_solutions/practice_problems.py
4. Read the result for each problem:
       [TODO]  - you have not written it yet
       [PASS]  - correct
       [FAIL]  - it runs, but the behaviour is wrong (the message says why)
       [ERROR] - your code crashed (the message says which error)
5. Keep going until you see "Score: 10/10". Then ask Claude: /review-practice
"""

from abc import ABC, abstractmethod   # you need these in Problem 7


# ---------------------------------------------------------------
# Problem 1: Mobile phone showroom  (class, __init__)    Level: Easy
# ---------------------------------------------------------------
class Phone:
    """
    REAL LIFE: A showroom keeps a card for every phone it sells.

    - Phone("Samsung", "Galaxy M14", 12999) stores brand, model and price
      in attributes with those names.
    - describe() returns the text  "Samsung Galaxy M14 - Rs 12999"
    - apply_discount(percent) lowers the price by price * percent // 100
      and returns the new price.

    Example:
        p = Phone("Redmi", "Note 13", 15000)
        p.apply_discount(10)  -> 13500
        p.describe()          -> "Redmi Note 13 - Rs 13500"
    """

    def __init__(self, brand, model, price):
        raise NotImplementedError  # delete this line and write your code

    def describe(self):
        raise NotImplementedError

    def apply_discount(self, percent):
        raise NotImplementedError


# ---------------------------------------------------------------
# Problem 2: Student report card  (attributes + methods)  Level: Easy
# ---------------------------------------------------------------
class Student:
    """
    REAL LIFE: A report card for one student.

    - Student("Priya", [85, 92, 78]) stores name and marks (a list).
    - total()   -> sum of marks                                  (255)
    - average() -> average rounded to 1 decimal; 0 if no marks   (85.0)
    - grade()   -> based on the average:
                   "A" if 90 or more, "B" if 75 or more,
                   "C" if 50 or more, otherwise "F"
    """

    def __init__(self, name, marks):
        raise NotImplementedError  # delete this line and write your code

    def total(self):
        raise NotImplementedError

    def average(self):
        raise NotImplementedError

    def grade(self):
        raise NotImplementedError


# ---------------------------------------------------------------
# Problem 3: Chai shop counter  (class variables,           Level: Easy
#            @classmethod, @staticmethod)
# ---------------------------------------------------------------
class ChaiOrder:
    """
    REAL LIFE: A chai shop takes many orders a day and wants to know how
    many cups it sold in total today.

    - Create two CLASS variables:  PRICE_PER_CUP = 15  and  total_cups = 0
    - ChaiOrder("Arun", 2) stores customer and cups, and adds the cups to
      ChaiOrder.total_cups. If cups is not valid, raise ValueError.
    - bill() -> cups * PRICE_PER_CUP
    - reset_day()        (classmethod)  -> sets total_cups back to 0
    - is_valid_cups(n)   (staticmethod) -> True if n is from 1 to 20
    """

    # create the two class variables here

    def __init__(self, customer, cups):
        raise NotImplementedError  # delete this line and write your code

    def bill(self):
        raise NotImplementedError

    @classmethod
    def reset_day(cls):
        raise NotImplementedError

    @staticmethod
    def is_valid_cups(cups):
        raise NotImplementedError


# ---------------------------------------------------------------
# Problem 4: Bank account  (encapsulation, @property)    Level: Medium
# ---------------------------------------------------------------
class BankAccount:
    """
    REAL LIFE: Nobody can change your balance directly. Money goes in and
    out only through the bank's counter, which checks the rules.

    - BankAccount("Arun", 1000)  -> owner and a PRIVATE balance
      (store it as self.__balance). Balance defaults to 0.
    - balance  -> a read-only @property. Writing  acc.balance = 5  must fail
      with AttributeError (just do not write a setter).
    - deposit(amount)  -> adds money, returns the new balance.
                          amount 0 or less -> ValueError
    - withdraw(amount) -> takes money, returns the new balance.
                          amount 0 or less, or more than the balance -> ValueError
    """

    def __init__(self, owner, balance=0):
        raise NotImplementedError  # delete this line and write your code

    def deposit(self, amount):
        raise NotImplementedError

    def withdraw(self, amount):
        raise NotImplementedError

    # write the balance @property here


# ---------------------------------------------------------------
# Problem 5: Employees and managers  (inheritance, super()) Level: Medium
# ---------------------------------------------------------------
class Employee:
    """
    REAL LIFE: Every employee has a monthly salary. A manager is an
    employee who also gets a yearly bonus and leads a team.

    - Employee("Arun", 30000) stores name and monthly_salary.
    - annual_salary() -> monthly_salary * 12
    - describe()      -> "Arun - Rs 360000 per year"
                         (use self.annual_salary() so it also works for managers)
    """

    def __init__(self, name, monthly_salary):
        raise NotImplementedError  # delete this line and write your code

    def annual_salary(self):
        raise NotImplementedError

    def describe(self):
        raise NotImplementedError


class Manager(Employee):
    """
    - Manager("Meena", 50000, 50000) -> name, monthly_salary (use super()),
      bonus, and an empty team list.
    - annual_salary() -> the employee's annual salary + bonus
                         (call super().annual_salary(), do not repeat the * 12)
    - add_member(employee) -> adds an Employee to the team
    - team_size() -> how many people are in the team

    Example: Manager("Meena", 50000, 50000).describe()
             -> "Meena - Rs 650000 per year"
    """

    def __init__(self, name, monthly_salary, bonus):
        raise NotImplementedError  # delete this line and write your code

    def annual_salary(self):
        raise NotImplementedError

    def add_member(self, employee):
        raise NotImplementedError

    def team_size(self):
        raise NotImplementedError


# ---------------------------------------------------------------
# Problem 6: OTP on many channels  (polymorphism)        Level: Medium
# ---------------------------------------------------------------
class SMS:
    """
    REAL LIFE: An app sends the same OTP by SMS, e-mail and WhatsApp.
    Each channel has its own message format and its own cost, but all of
    them have the SAME two methods, so one loop can use any of them.

    SMS:      send("Priya", 4821) -> "SMS to Priya: Your OTP is 4821"
              cost()              -> 20   (paise per message)
    Email:    send("Priya", 4821) -> "Email to Priya: Your OTP is 4821"
              cost()              -> 0
    WhatsApp: send("Priya", 4821) -> "WhatsApp to Priya: Your OTP is 4821"
              cost()              -> 50
    """

    def send(self, to, otp):
        raise NotImplementedError  # delete this line and write your code

    def cost(self):
        raise NotImplementedError


class Email:
    def send(self, to, otp):
        raise NotImplementedError

    def cost(self):
        raise NotImplementedError


class WhatsApp:
    def send(self, to, otp):
        raise NotImplementedError

    def cost(self):
        raise NotImplementedError


def broadcast(channels, to, otp):
    """
    Send the OTP on every channel in the list.
    Return a tuple: (list of the messages, total cost in paise).
    Do NOT check which class each channel is: just call send() and cost().

    Example: broadcast([SMS(), WhatsApp()], "Ravi", 1234)
             -> (["SMS to Ravi: Your OTP is 1234",
                  "WhatsApp to Ravi: Your OTP is 1234"], 70)
    """
    raise NotImplementedError


# ---------------------------------------------------------------
# Problem 7: Ride booking fares  (abstraction)           Level: Medium
# ---------------------------------------------------------------
class Ride:
    """
    REAL LIFE: A ride app offers Auto, Cab and Bike Taxi. Every ride MUST
    know how to calculate its fare, but each one does it differently.

    Make Ride an ABSTRACT class: inherit from ABC and mark fare() with
    @abstractmethod, so that Ride() itself raises TypeError.

    - fare(km)    -> abstract; each child writes its own
    - summary(km) -> a normal method in Ride, written ONCE, for example
                     "Auto: 5 km = Rs 95"   (uses self.name and self.fare(km))

    Fares (whole rupees):
        AutoRide      name "Auto"       25 + 14 per km
        CabRide       name "Cab"        50 + 18 per km
        BikeTaxiRide  name "Bike Taxi"  15 +  8 per km
    """

    def fare(self, km):
        raise NotImplementedError

    def summary(self, km):
        raise NotImplementedError


class AutoRide(Ride):
    name = "Auto"

    def fare(self, km):
        raise NotImplementedError  # delete this line and write your code


class CabRide(Ride):
    name = "Cab"

    def fare(self, km):
        raise NotImplementedError


class BikeTaxiRide(Ride):
    name = "Bike Taxi"

    def fare(self, km):
        raise NotImplementedError


def cheapest_ride(rides, km):
    """Return the NAME of the ride with the lowest fare for km kilometres."""
    raise NotImplementedError


# ---------------------------------------------------------------
# Problem 8: Money in rupees and paise  (dunder methods)   Level: Hard
# ---------------------------------------------------------------
class Money:
    """
    REAL LIFE: Prices like Rs 12.50 must add up exactly. Floats can give
    12.499999, so store everything as whole PAISE (1 rupee = 100 paise).

    - Money(12, 50) -> store total paise in self.paise (1250).
      Money(1, 150) is the same as Money(2, 50). paise defaults to 0.
    - str(Money(12, 50)) -> "Rs 12.50"    str(Money(0, 5)) -> "Rs 0.05"
    - Money(10) + Money(0, 75)  -> Money(10, 75)        (__add__)
    - Money(2, 50) * 3          -> Money(7, 50)         (__mul__ with an int)
    - Money(1, 150) == Money(2, 50) -> True             (__eq__)
      Comparing with something that is not Money must give False, not crash.
    - Money(1) < Money(2) -> True, so sorted() works     (__lt__)
    """

    def __init__(self, rupees, paise=0):
        raise NotImplementedError  # delete this line and write your code

    def __str__(self):
        raise NotImplementedError

    def __add__(self, other):
        raise NotImplementedError

    def __mul__(self, times):
        raise NotImplementedError

    def __eq__(self, other):
        raise NotImplementedError

    def __lt__(self, other):
        raise NotImplementedError


# ---------------------------------------------------------------
# Problem 9: College library  (composition)              Level: Hard
# ---------------------------------------------------------------
class Book:
    """Book("Wings of Fire", "A P J Abdul Kalam") -> title, author, is_available = True"""

    def __init__(self, title, author):
        raise NotImplementedError  # delete this line and write your code


class Member:
    """Member("Priya") -> name, and borrowed = [] (a list of Book objects). MAX_BOOKS = 3"""

    MAX_BOOKS = 3

    def __init__(self, name):
        raise NotImplementedError


class Library:
    """
    REAL LIFE: A library HAS books and lends them to members.

    - Library() starts with no books. Keep them in a dict: title -> Book.
    - add_book(book)            -> add a Book object
    - borrow(member, title)     -> give the book to the member:
          book.is_available becomes False, the Book goes into member.borrowed
          Raise ValueError if: the title is not in the library, the book is
          already borrowed, or the member already has MAX_BOOKS books.
    - return_book(member, title) -> the reverse. Raise ValueError if the
          member does not have that book.
    - available_titles() -> SORTED list of titles that can be borrowed now
    """

    def __init__(self):
        raise NotImplementedError

    def add_book(self, book):
        raise NotImplementedError

    def borrow(self, member, title):
        raise NotImplementedError

    def return_book(self, member, title):
        raise NotImplementedError

    def available_titles(self):
        raise NotImplementedError


# ---------------------------------------------------------------
# Problem 10: Shopping cart with coupons  (everything)    Level: Hard
# ---------------------------------------------------------------
class Product:
    """Product("Wireless Mouse", 599, 5) -> name, price (rupees), stock"""

    def __init__(self, name, price, stock):
        raise NotImplementedError  # delete this line and write your code


class Cart:
    """
    REAL LIFE: The cart of an online shop (like your OOPS/ecommerce project).

    - add(product, qty)  -> add qty of a product. Adding the same product
          again increases its quantity. Raise ValueError if qty is 0 or less,
          or if the TOTAL quantity in the cart would be more than product.stock.
    - remove(name)       -> remove that product completely; ValueError if absent
    - len(cart)          -> total number of pieces in the cart     (__len__)
    - subtotal()         -> sum of price x quantity
    - apply_coupon(code) -> remember the coupon. Only "FLAT100" and "SAVE10"
          exist; any other code -> ValueError.
    - final_total()      -> subtotal minus the discount, where
          FLAT100 = Rs 100 off, but only if subtotal is 500 or more
          SAVE10  = 10% off (subtotal * 10 // 100), at most Rs 200 off
          no coupon = no discount
    - checkout() -> reduce each product's stock by its quantity, empty the
          cart, forget the coupon, and return the final total.
          ValueError if the cart is empty.
    """

    def __init__(self):
        raise NotImplementedError

    def add(self, product, qty):
        raise NotImplementedError

    def remove(self, name):
        raise NotImplementedError

    def __len__(self):
        raise NotImplementedError

    def subtotal(self):
        raise NotImplementedError

    def apply_coupon(self, code):
        raise NotImplementedError

    def final_total(self):
        raise NotImplementedError

    def checkout(self):
        raise NotImplementedError


# =====================================================================
# SELF-CHECK - run this file to test your answers. Do not edit below.
# =====================================================================
def _expect_error(error_type, call_text, func, *args):
    try:
        result = func(*args)
    except error_type:
        return
    raise AssertionError(f"{call_text} should raise {error_type.__name__}, but it returned {result!r}")


def _check_phone():
    p = Phone("Samsung", "Galaxy M14", 12999)
    assert (p.brand, p.model, p.price) == ("Samsung", "Galaxy M14", 12999), \
        f"Phone('Samsung', 'Galaxy M14', 12999) should store brand, model, price; got {vars(p)!r}"
    got = p.describe()
    assert got == "Samsung Galaxy M14 - Rs 12999", \
        f"describe() should be 'Samsung Galaxy M14 - Rs 12999', got {got!r}"
    q = Phone("Redmi", "Note 13", 15000)
    got = q.apply_discount(10)
    assert got == 13500, f"Phone(..., 15000).apply_discount(10) should return 13500, got {got!r}"
    got = q.describe()
    assert got == "Redmi Note 13 - Rs 13500", \
        f"after the discount describe() should be 'Redmi Note 13 - Rs 13500', got {got!r}"


def _check_student():
    s = Student("Priya", [85, 92, 78])
    assert s.total() == 255, f"Student('Priya', [85, 92, 78]).total() should be 255, got {s.total()!r}"
    assert s.average() == 85.0, f"average() should be 85.0, got {s.average()!r}"
    assert s.grade() == "B", f"grade() with average 85.0 should be 'B', got {s.grade()!r}"
    cases = [([90, 90], "A"), ([75], "B"), ([50, 50], "C"), ([49], "F"), ([], "F")]
    for marks, expected in cases:
        got = Student("X", marks).grade()
        assert got == expected, f"Student('X', {marks}).grade() should be {expected!r}, got {got!r}"
    got = Student("X", [70, 81, 66]).average()
    assert got == 72.3, f"Student('X', [70, 81, 66]).average() should be 72.3, got {got!r}"
    got = Student("X", []).average()
    assert got == 0, f"Student('X', []).average() should be 0, got {got!r}"


def _check_chai_order():
    ChaiOrder.reset_day()
    assert getattr(ChaiOrder, "PRICE_PER_CUP", None) == 15, \
        "ChaiOrder.PRICE_PER_CUP should be a class variable equal to 15"
    assert ChaiOrder.total_cups == 0, f"after reset_day() total_cups should be 0, got {ChaiOrder.total_cups!r}"
    a = ChaiOrder("Arun", 2)
    ChaiOrder("Priya", 3)
    assert ChaiOrder.total_cups == 5, \
        f"after orders of 2 and 3 cups, ChaiOrder.total_cups should be 5, got {ChaiOrder.total_cups!r}"
    assert a.bill() == 30, f"ChaiOrder('Arun', 2).bill() should be 30, got {a.bill()!r}"
    for cups, expected in [(1, True), (20, True), (0, False), (21, False)]:
        got = ChaiOrder.is_valid_cups(cups)
        assert got == expected, f"ChaiOrder.is_valid_cups({cups}) should be {expected}, got {got!r}"
    _expect_error(ValueError, "ChaiOrder('Ravi', 0)", ChaiOrder, "Ravi", 0)
    ChaiOrder.reset_day()
    assert ChaiOrder.total_cups == 0, f"reset_day() should set total_cups to 0, got {ChaiOrder.total_cups!r}"


def _check_bank_account():
    acc = BankAccount("Arun", 1000)
    assert acc.balance == 1000, f"BankAccount('Arun', 1000).balance should be 1000, got {acc.balance!r}"
    assert "_BankAccount__balance" in vars(acc), \
        "store the balance in a private attribute named self.__balance"
    assert acc.deposit(500) == 1500, "deposit(500) on 1000 should return 1500"
    assert acc.withdraw(200) == 1300, "withdraw(200) on 1500 should return 1300"
    assert acc.balance == 1300, f"balance should now be 1300, got {acc.balance!r}"
    _expect_error(ValueError, "withdraw(5000) with balance 1300", acc.withdraw, 5000)
    _expect_error(ValueError, "deposit(0)", acc.deposit, 0)
    _expect_error(ValueError, "withdraw(-50)", acc.withdraw, -50)
    assert acc.balance == 1300, f"failed operations must not change the balance; got {acc.balance!r}"
    try:
        acc.balance = 1000000
    except AttributeError:
        pass
    else:
        raise AssertionError("acc.balance = 1000000 should raise AttributeError (balance must be read-only)")
    assert BankAccount("Meena").balance == 0, "BankAccount('Meena') should start with balance 0"


def _check_employees():
    e = Employee("Arun", 30000)
    assert e.annual_salary() == 360000, f"Employee('Arun', 30000).annual_salary() should be 360000, got {e.annual_salary()!r}"
    assert e.describe() == "Arun - Rs 360000 per year", f"describe() should be 'Arun - Rs 360000 per year', got {e.describe()!r}"
    m = Manager("Meena", 50000, 50000)
    assert isinstance(m, Employee), "Manager must inherit from Employee"
    assert m.monthly_salary == 50000, "Manager should store monthly_salary (call super().__init__)"
    assert m.annual_salary() == 650000, f"Manager('Meena', 50000, 50000).annual_salary() should be 650000, got {m.annual_salary()!r}"
    assert m.describe() == "Meena - Rs 650000 per year", \
        f"Manager describe() should be 'Meena - Rs 650000 per year', got {m.describe()!r}"
    assert m.team_size() == 0, "a new manager's team_size() should be 0"
    m.add_member(e)
    m.add_member(Employee("Ravi", 25000))
    assert m.team_size() == 2, f"after adding 2 members team_size() should be 2, got {m.team_size()!r}"


def _check_otp_channels():
    expected = {SMS: ("SMS to Priya: Your OTP is 4821", 20),
                Email: ("Email to Priya: Your OTP is 4821", 0),
                WhatsApp: ("WhatsApp to Priya: Your OTP is 4821", 50)}
    for cls, (message, cost) in expected.items():
        got = cls().send("Priya", 4821)
        assert got == message, f"{cls.__name__}().send('Priya', 4821) should be {message!r}, got {got!r}"
        got = cls().cost()
        assert got == cost, f"{cls.__name__}().cost() should be {cost}, got {got!r}"
    got = broadcast([SMS(), WhatsApp()], "Ravi", 1234)
    want = (["SMS to Ravi: Your OTP is 1234", "WhatsApp to Ravi: Your OTP is 1234"], 70)
    assert got == want, f"broadcast([SMS(), WhatsApp()], 'Ravi', 1234) should be {want}, got {got!r}"
    got = broadcast([], "Ravi", 1234)
    assert got == ([], 0), f"broadcast([], 'Ravi', 1234) should be ([], 0), got {got!r}"


def _check_rides():
    for cls, km, fare in [(AutoRide, 5, 95), (CabRide, 5, 140), (BikeTaxiRide, 5, 55), (AutoRide, 0, 25)]:
        got = cls().fare(km)
        assert got == fare, f"{cls.__name__}().fare({km}) should be {fare}, got {got!r}"
    got = AutoRide().summary(5)
    assert got == "Auto: 5 km = Rs 95", f"AutoRide().summary(5) should be 'Auto: 5 km = Rs 95', got {got!r}"
    got = BikeTaxiRide().summary(10)
    assert got == "Bike Taxi: 10 km = Rs 95", f"BikeTaxiRide().summary(10) should be 'Bike Taxi: 10 km = Rs 95', got {got!r}"
    assert issubclass(Ride, ABC), "Ride should inherit from ABC"
    _expect_error(TypeError, "Ride()", Ride)
    got = cheapest_ride([AutoRide(), CabRide(), BikeTaxiRide()], 3)
    assert got == "Bike Taxi", f"cheapest_ride(all three, 3) should be 'Bike Taxi', got {got!r}"
    got = cheapest_ride([AutoRide(), CabRide()], 3)
    assert got == "Auto", f"cheapest_ride([Auto, Cab], 3) should be 'Auto', got {got!r}"


def _check_money():
    for args, text in [((12, 50), "Rs 12.50"), ((5,), "Rs 5.00"), ((0, 5), "Rs 0.05"), ((1, 150), "Rs 2.50")]:
        got = str(Money(*args))
        assert got == text, f"str(Money{args}) should be {text!r}, got {got!r}"
    assert Money(12, 50).paise == 1250, "Money(12, 50).paise should be 1250"
    assert Money(1, 150) == Money(2, 50), "Money(1, 150) == Money(2, 50) should be True"
    assert not (Money(1) == Money(2)), "Money(1) == Money(2) should be False"
    got = Money(10) + Money(0, 75)
    assert isinstance(got, Money) and got == Money(10, 75), \
        f"Money(10) + Money(0, 75) should be a Money equal to Rs 10.75, got {got!r}"
    got = Money(2, 50) * 3
    assert isinstance(got, Money) and got == Money(7, 50), \
        f"Money(2, 50) * 3 should be a Money equal to Rs 7.50, got {got!r}"
    assert Money(1) < Money(2), "Money(1) < Money(2) should be True"
    got = [str(m) for m in sorted([Money(5), Money(1, 99), Money(3)])]
    assert got == ["Rs 1.99", "Rs 3.00", "Rs 5.00"], f"sorted Money list should be ['Rs 1.99', 'Rs 3.00', 'Rs 5.00'], got {got}"
    assert (Money(1) == "Rs 1.00") is False, "Money(1) == 'Rs 1.00' should be False (not crash)"


def _check_library():
    lib = Library()
    for title, author in [("Wings of Fire", "A P J Abdul Kalam"), ("Ponniyin Selvan", "Kalki"),
                          ("Godaan", "Premchand"), ("The Guide", "R K Narayan")]:
        lib.add_book(Book(title, author))
    priya, ravi = Member("Priya"), Member("Ravi")
    got = lib.available_titles()
    want = ["Godaan", "Ponniyin Selvan", "The Guide", "Wings of Fire"]
    assert got == want, f"available_titles() should be {want}, got {got!r}"
    lib.borrow(priya, "Wings of Fire")
    assert [b.title for b in priya.borrowed] == ["Wings of Fire"], \
        "after borrow, priya.borrowed should hold the Book object 'Wings of Fire'"
    assert "Wings of Fire" not in lib.available_titles(), "a borrowed book must not be in available_titles()"
    _expect_error(ValueError, "borrowing a book that is already borrowed", lib.borrow, ravi, "Wings of Fire")
    _expect_error(ValueError, "borrowing a title the library does not have", lib.borrow, ravi, "Harry Potter")
    lib.borrow(priya, "Godaan")
    lib.borrow(priya, "The Guide")
    _expect_error(ValueError, "borrowing a 4th book (MAX_BOOKS is 3)", lib.borrow, priya, "Ponniyin Selvan")
    _expect_error(ValueError, "returning a book the member does not have", lib.return_book, ravi, "Godaan")
    lib.return_book(priya, "Godaan")
    assert len(priya.borrowed) == 2, f"after returning 1 of 3 books priya should have 2, got {len(priya.borrowed)}"
    got = lib.available_titles()
    assert got == ["Godaan", "Ponniyin Selvan"], f"available_titles() should be ['Godaan', 'Ponniyin Selvan'], got {got!r}"


def _check_cart():
    mouse = Product("Wireless Mouse", 599, 5)
    book = Product("Python Book", 450, 2)
    cart = Cart()
    assert len(cart) == 0, "a new cart should have len 0"
    cart.add(mouse, 1)
    cart.add(book, 2)
    assert len(cart) == 3, f"after adding 1 mouse and 2 books len(cart) should be 3, got {len(cart)}"
    assert cart.subtotal() == 1499, f"subtotal() should be 1499, got {cart.subtotal()!r}"
    _expect_error(ValueError, "adding 1 more book when stock is 2 and the cart already has 2", cart.add, book, 1)
    _expect_error(ValueError, "cart.add(mouse, 0)", cart.add, mouse, 0)
    assert cart.final_total() == 1499, f"final_total() without a coupon should be 1499, got {cart.final_total()!r}"
    cart.apply_coupon("SAVE10")
    assert cart.final_total() == 1350, f"final_total() with SAVE10 on 1499 should be 1350, got {cart.final_total()!r}"
    cart.apply_coupon("FLAT100")
    assert cart.final_total() == 1399, f"final_total() with FLAT100 on 1499 should be 1399, got {cart.final_total()!r}"
    _expect_error(ValueError, "apply_coupon('FREE')", cart.apply_coupon, "FREE")
    cart.remove("Python Book")
    assert len(cart) == 1 and cart.subtotal() == 599, "after remove('Python Book') the cart should have only the mouse"
    _expect_error(ValueError, "remove('Laptop') when it is not in the cart", cart.remove, "Laptop")
    cart.add(mouse, 1)
    paid = cart.checkout()
    assert paid == 1098, f"checkout() of 2 mice (1198) with FLAT100 should return 1098, got {paid!r}"
    assert mouse.stock == 3, f"after buying 2 mice the stock should be 3, got {mouse.stock!r}"
    assert len(cart) == 0, "after checkout() the cart should be empty"
    _expect_error(ValueError, "checkout() on an empty cart", cart.checkout)

    small = Cart()
    small.add(book, 1)
    small.apply_coupon("FLAT100")
    assert small.final_total() == 450, f"FLAT100 on a subtotal of 450 (below 500) should give 450, got {small.final_total()!r}"
    big = Cart()
    big.add(Product("Smart TV", 30000, 1), 1)
    big.apply_coupon("SAVE10")
    assert big.final_total() == 29800, f"SAVE10 is capped at Rs 200: 30000 should become 29800, got {big.final_total()!r}"


CHECKS = [
    ("1. Mobile phone showroom", _check_phone),
    ("2. Student report card", _check_student),
    ("3. Chai shop counter", _check_chai_order),
    ("4. Bank account", _check_bank_account),
    ("5. Employees and managers", _check_employees),
    ("6. OTP on many channels", _check_otp_channels),
    ("7. Ride booking fares", _check_rides),
    ("8. Money in rupees and paise", _check_money),
    ("9. College library", _check_library),
    ("10. Shopping cart with coupons", _check_cart),
]


def run_self_check():
    passed = 0
    for title, check in CHECKS:
        try:
            check()
        except NotImplementedError:
            print(f"[TODO]  {title}")
        except AssertionError as error:
            print(f"[FAIL]  {title} -> {error}")
        except Exception as error:
            print(f"[ERROR] {title} -> {type(error).__name__}: {error}")
        else:
            print(f"[PASS]  {title}")
            passed += 1
    print(f"\nScore: {passed}/{len(CHECKS)}")


if __name__ == "__main__":
    run_self_check()
