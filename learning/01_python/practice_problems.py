"""
PYTHON - PRACTICE PROBLEMS (revision)
=====================================

Ten real-life problems, easy to hard. Each one is a function for you to fill in.

HOW TO USE
----------
1. Copy this file into your own folder (do not solve it here, keep this one clean):
       mkdir learning/01_python/my_solutions
       copy learning/01_python/practice_problems.py learning/01_python/my_solutions/
2. Open YOUR copy. In each function, delete the line
       raise NotImplementedError
   and write your code.
3. Run your copy:
       python learning/01_python/my_solutions/practice_problems.py
4. Read the result for each problem:
       [TODO]  - you have not written it yet
       [PASS]  - correct
       [FAIL]  - it runs, but the answer is wrong (the message says why)
       [ERROR] - your code crashed (the message says which error)
5. Keep going until you see "Score: 10/10". Then ask Claude: /review-practice
"""


# ---------------------------------------------------------------
# Problem 1: Electricity bill  (if / elif / else)        Level: Easy
# ---------------------------------------------------------------
def electricity_bill(units):
    """
    REAL LIFE: The electricity board charges in SLABS. Each slab has its
    own rate, and you pay each slab's rate only for the units inside it.

        Units 1   to 100   ->  free
        Units 101 to 200   ->  Rs 2 per unit
        Units 201 to 500   ->  Rs 5 per unit
        Units above 500    ->  Rs 8 per unit

    Return the bill amount in rupees (a whole number).

    Example: electricity_bill(250) -> 450
             (first 100 free + 100 units x Rs 2 + 50 units x Rs 5 = 200 + 250)
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 2: Mobile number check  (strings)              Level: Easy
# ---------------------------------------------------------------
def is_valid_mobile(number):
    """
    REAL LIFE: A sign-up form must accept only valid Indian mobile numbers.

    Rules:
      - Spaces do not matter: "98765 43210" is the same as "9876543210".
      - The number may start with "+91" or with "0". Ignore that prefix.
      - After that, it must be EXACTLY 10 digits.
      - The first of those 10 digits must be 6, 7, 8 or 9.

    Return True if valid, otherwise False.

    Examples: is_valid_mobile("+91 98765 43210") -> True
              is_valid_mobile("5876543210")      -> False  (starts with 5)
              is_valid_mobile("98765abc10")      -> False  (letters)
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 3: Wedding guest list  (sets)                  Level: Easy
# ---------------------------------------------------------------
def guest_summary(family_a, family_b):
    """
    REAL LIFE: Two families each wrote a guest list for a wedding. Some
    names are on both lists, and some names are written twice by mistake.

    Return a tuple of two things:
      1. a SORTED list of guests who are on BOTH lists
      2. how many DIFFERENT guests are invited in total

    Example:
        guest_summary(["Arun", "Priya", "Meena", "Arun"],
                      ["Priya", "Ravi", "Meena"])
        -> (["Meena", "Priya"], 4)
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 4: Split the restaurant bill  (*args, keyword args)  Level: Easy
# ---------------------------------------------------------------
def split_bill(*amounts, people=2, tip_percent=0):
    """
    REAL LIFE: Friends eat out and order several dishes. Split the bill.

      - amounts      : the price of each dish (any number of them)
      - people       : how many friends share the bill (default 2)
      - tip_percent  : tip on the total, in percent (default 0)
                       tip = total * tip_percent // 100

    Each person pays (total + tip) / people, ROUNDED UP to the next whole
    rupee, so the restaurant is never paid less.
    If people is less than 1, raise ValueError.

    Examples: split_bill(300, 450, 250, people=4)        -> 250
              split_bill(500, people=3, tip_percent=10)  -> 184  (550 / 3 = 183.33)
              split_bill(100, 101)                       -> 101  (201 / 2 = 100.5)
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 5: Swiggy cart total  (lists of tuples, loops)  Level: Medium
# ---------------------------------------------------------------
def swiggy_total(cart):
    """
    REAL LIFE: A food delivery cart is a list of (item, price, quantity).

      subtotal     = sum of price x quantity for every item
      GST          = 5% of subtotal, rounded down  ->  subtotal * 5 // 100
      delivery fee = Rs 40 if subtotal is below Rs 199, otherwise free

    Return subtotal + GST + delivery fee.
    An empty cart costs 0 (no delivery fee for nothing!).

    Example:
        swiggy_total([("Biryani", 180, 1), ("Coke", 40, 2)])  -> 273
        (subtotal 260, GST 13, delivery free)
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 6: WhatsApp word count  (dictionaries)          Level: Medium
# ---------------------------------------------------------------
def word_count(message):
    """
    REAL LIFE: Find which words a friend uses most in a WhatsApp message.

    Rules:
      - Upper and lower case are the same word: "Hi" and "hi" -> "hi".
      - Remove these punctuation marks:  .  ,  !  ?
      - Do not count empty words (for example, "..." on its own is not a word).

    Return a dictionary: word -> how many times it appears.

    Example:
        word_count("Hi hi! How are you? Are you coming?")
        -> {"hi": 2, "how": 1, "are": 2, "you": 2, "coming": 1}
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 7: Attendance shortage  (while loop, default args)  Level: Medium
# ---------------------------------------------------------------
def classes_needed(attended, total, required=75):
    """
    REAL LIFE: College says you need `required` percent attendance to write
    the exam. You have attended `attended` classes out of `total`.

    From today you attend EVERY class. How many more classes must you
    attend so that your attendance becomes `required` percent or more?
    If you are already eligible, return 0.

    Tip: avoid decimals. "a / t >= r / 100" is the same as
         "100 * a >= r * t".

    Examples: classes_needed(30, 50)              -> 30   (60 / 80 = 75%)
              classes_needed(40, 50)              -> 0    (already 80%)
              classes_needed(10, 40, required=50) -> 20
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 8: ATM cash withdrawal  (loops, // and %)       Level: Medium
# ---------------------------------------------------------------
def atm_notes(amount):
    """
    REAL LIFE: An ATM has Rs 500, Rs 200 and Rs 100 notes. It must give
    the FEWEST notes possible.

    Return a dictionary: note value -> how many notes. Only include notes
    that are actually given.

    If amount is 0 or less, or not a multiple of 100, raise ValueError.

    Examples: atm_notes(1800) -> {500: 3, 200: 1, 100: 1}
              atm_notes(400)  -> {200: 2}
              atm_notes(250)  -> raises ValueError
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 9: Marks from a messy register  (try / except)  Level: Medium
# ---------------------------------------------------------------
def average_marks(register_text):
    """
    REAL LIFE: A teacher typed marks separated by commas, but the register
    is messy: "AB" for absent, typing mistakes, extra spaces.

    Rules:
      - Use only entries that are whole numbers from 0 to 100.
      - Skip everything else (use try / except around int()).
      - Return the average rounded to 1 decimal place.
      - If there are no valid marks, return 0.

    Examples: average_marks("85, 90, AB, 70")  -> 81.7
              average_marks("40, 105, -5, 60") -> 50.0  (105 and -5 skipped)
              average_marks("AB, AB")          -> 0

    BONUS: after it passes, rewrite it with a helper function and a list
    comprehension.
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 10: Monthly expense report  (file handling)     Level: Hard
# ---------------------------------------------------------------
def expense_report(file_path):
    """
    REAL LIFE: You note every expense in a CSV text file:

        date,category,amount
        2026-12-01,Groceries,450
        2026-12-02,Travel,120
        2026-12-03, groceries ,300

        2026-12-06,Travel,abc
        2026-12-07,Snacks

    Read the file (use "with open(...)") and return a dictionary:
    category -> total amount (whole number).

    Rules:
      - The first line is the header. Skip it.
      - Skip blank lines.
      - Skip broken lines: missing amount, or amount is not a number.
      - Category names ignore extra spaces and case. Write them in Title
        Case in the result: " groceries " and "Groceries" -> "Groceries".

    For the file above -> {"Groceries": 750, "Travel": 120}
    """
    raise NotImplementedError  # delete this line and write your code


# =====================================================================
# SELF-CHECK - run this file to test your answers. Do not edit below.
# =====================================================================
import os
import tempfile


def _expect_value_error(call_text, func, *args, **kwargs):
    try:
        result = func(*args, **kwargs)
    except ValueError:
        return
    raise AssertionError(f"{call_text} should raise ValueError, but it returned {result!r}")


def _check_electricity_bill():
    for units, expected in [(150, 100), (0, 0), (100, 0), (200, 200),
                            (250, 450), (500, 1700), (600, 2500)]:
        got = electricity_bill(units)
        assert got == expected, f"electricity_bill({units}) should be {expected}, got {got!r}"


def _check_is_valid_mobile():
    cases = [("9876543210", True), ("+91 98765 43210", True), ("09876543210", True),
             ("6000000000", True), ("5876543210", False), ("98765", False),
             ("98765abc10", False), ("", False), ("+91987654321", False),
             ("987654321012", False)]
    for number, expected in cases:
        got = is_valid_mobile(number)
        assert got == expected, f"is_valid_mobile({number!r}) should be {expected}, got {got!r}"


def _check_guest_summary():
    cases = [((["Arun", "Priya", "Meena", "Arun"], ["Priya", "Ravi", "Meena"]), (["Meena", "Priya"], 4)),
             (([], []), ([], 0)),
             ((["Kavi"], ["Ravi"]), ([], 2)),
             ((["Zara", "Anu"], ["Anu", "Zara", "Anu"]), (["Anu", "Zara"], 2))]
    for (a, b), expected in cases:
        got = guest_summary(a, b)
        assert got == expected, f"guest_summary({a}, {b}) should be {expected}, got {got!r}"


def _check_split_bill():
    got = split_bill(300, 450, 250, people=4)
    assert got == 250, f"split_bill(300, 450, 250, people=4) should be 250, got {got!r}"
    got = split_bill(100, 101)
    assert got == 101, f"split_bill(100, 101) should be 101 (people defaults to 2, round up), got {got!r}"
    got = split_bill(500, people=3, tip_percent=10)
    assert got == 184, f"split_bill(500, people=3, tip_percent=10) should be 184, got {got!r}"
    got = split_bill(people=3)
    assert got == 0, f"split_bill(people=3) with no dishes should be 0, got {got!r}"
    got = split_bill(600, people=3)
    assert got == 200, f"split_bill(600, people=3) should be 200 (exact, no rounding up), got {got!r}"
    _expect_value_error("split_bill(100, people=0)", split_bill, 100, people=0)


def _check_swiggy_total():
    cases = [([("Biryani", 180, 1), ("Coke", 40, 2)], 273),
             ([("Idli", 30, 2)], 103),
             ([], 0),
             ([("Dosa", 199, 1)], 208),
             ([("Tea", 20, 1)], 61)]
    for cart, expected in cases:
        got = swiggy_total(cart)
        assert got == expected, f"swiggy_total({cart}) should be {expected}, got {got!r}"


def _check_word_count():
    cases = [("Hi hi! How are you? Are you coming?",
              {"hi": 2, "how": 1, "are": 2, "you": 2, "coming": 1}),
             ("", {}),
             ("Ok. OK, ok!", {"ok": 3}),
             ("Wait ... what?", {"wait": 1, "what": 1})]
    for message, expected in cases:
        got = word_count(message)
        assert got == expected, f"word_count({message!r}) should be {expected}, got {got!r}"


def _check_classes_needed():
    cases = [((30, 50), {}, 30), ((40, 50), {}, 0), ((0, 0), {}, 0),
             ((75, 100), {}, 0), ((74, 100), {}, 4), ((10, 40), {"required": 50}, 20)]
    for args, kwargs, expected in cases:
        got = classes_needed(*args, **kwargs)
        call = f"classes_needed({args[0]}, {args[1]}" + (f", required={kwargs['required']})" if kwargs else ")")
        assert got == expected, f"{call} should be {expected}, got {got!r}"


def _check_atm_notes():
    cases = [(1800, {500: 3, 200: 1, 100: 1}), (500, {500: 1}),
             (300, {200: 1, 100: 1}), (400, {200: 2}), (100, {100: 1})]
    for amount, expected in cases:
        got = atm_notes(amount)
        assert got == expected, f"atm_notes({amount}) should be {expected}, got {got!r}"
    for bad in (250, 0, -500):
        _expect_value_error(f"atm_notes({bad})", atm_notes, bad)


def _check_average_marks():
    cases = [("85, 90, AB, 70", 81.7), ("", 0), ("AB, absent", 0),
             (" 100 ,  50 ", 75.0), ("40, 105, -5, 60", 50.0), ("33", 33.0)]
    for text, expected in cases:
        got = average_marks(text)
        assert got == expected, f"average_marks({text!r}) should be {expected}, got {got!r}"


def _check_expense_report():
    content = ("date,category,amount\n"
               "2026-12-01,Groceries,450\n"
               "2026-12-02,Travel,120\n"
               "2026-12-03, groceries ,300\n"
               "\n"
               "2026-12-05,Rent,8000\n"
               "2026-12-06,Travel,abc\n"
               "2026-12-07,Snacks\n"
               "2026-12-08,travel,80\n")
    expected = {"Groceries": 750, "Travel": 200, "Rent": 8000}
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "expenses.csv")
        with open(path, "w") as f:
            f.write(content)
        got = expense_report(path)
        assert got == expected, f"expense_report(<sample file>) should be {expected}, got {got!r}"

        with open(path, "w") as f:
            f.write("date,category,amount\n")
        got = expense_report(path)
        assert got == {}, f"expense_report(<file with only the header>) should be {{}}, got {got!r}"


CHECKS = [
    ("1. Electricity bill", _check_electricity_bill),
    ("2. Mobile number check", _check_is_valid_mobile),
    ("3. Wedding guest list", _check_guest_summary),
    ("4. Split the restaurant bill", _check_split_bill),
    ("5. Swiggy cart total", _check_swiggy_total),
    ("6. WhatsApp word count", _check_word_count),
    ("7. Attendance shortage", _check_classes_needed),
    ("8. ATM cash withdrawal", _check_atm_notes),
    ("9. Marks from a messy register", _check_average_marks),
    ("10. Monthly expense report", _check_expense_report),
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
