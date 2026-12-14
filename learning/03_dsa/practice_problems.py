"""
DSA - PRACTICE PROBLEMS (revision)
==================================

Ten real-life problems, easy to hard. Each one is a function for you to fill in.

HOW TO USE
----------
1. Copy this file into your own folder (do not solve it here, keep this one clean):
       mkdir learning/03_dsa/my_solutions
       copy learning/03_dsa/practice_problems.py learning/03_dsa/my_solutions/
2. Open YOUR copy. In each function, delete the line
       raise NotImplementedError
   and write your code.
3. Above each solution, write its Big-O as a comment, for example:
       # Time: O(n)  Space: O(n)
   The self-check cannot test Big-O. Ask Claude /review-practice for that.
4. Run your copy:
       python learning/03_dsa/my_solutions/practice_problems.py
5. Read the result for each problem:
       [TODO]  - you have not written it yet
       [PASS]  - correct
       [FAIL]  - it runs, but the answer is wrong (the message says why)
       [ERROR] - your code crashed (the message says which error)
6. Keep going until you see "Score: 10/10".
"""

from collections import deque   # useful for Problems 2 and 10


# ---------------------------------------------------------------
# Problem 1: Browser back button  (stack)                Level: Easy
# ---------------------------------------------------------------
def browser_back(actions):
    """
    REAL LIFE: Your browser remembers the pages you came from. "Back" takes
    you to the page you visited just before - the LAST one in.

    You start on the page "home". `actions` is a list of strings:
        "visit <page>"  -> go to that page
        "back"          -> go to the previous page
                           (if there is no previous page, stay where you are)
    Return the page you are on at the end.

    Example:
        browser_back(["visit google.com", "visit youtube.com", "back",
                      "visit swiggy.com", "back"])  -> "google.com"

    Big-O target: Time O(n), where n = number of actions.
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 2: Railway ticket counter  (queue)             Level: Easy
# ---------------------------------------------------------------
def ticket_counter(events):
    """
    REAL LIFE: People join the BACK of the line; the clerk serves the
    person at the FRONT. First come, first served.

    `events` is a list of strings:
        "join <name>"  -> that person joins the line
        "serve"        -> the clerk serves the person at the front
                          (if nobody is waiting, nothing happens)
    Return the list of names in the order they were served.

    Example:
        ticket_counter(["join Arun", "join Priya", "serve",
                        "join Ravi", "serve", "serve", "serve"])
        -> ["Arun", "Priya", "Ravi"]

    Use collections.deque: popleft() is O(1); list.pop(0) is O(n).
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 3: Merge two token counters  (two pointers)    Level: Easy
# ---------------------------------------------------------------
def merge_tokens(counter_a, counter_b):
    """
    REAL LIFE: A hospital has two token counters. Each gives out tokens in
    increasing order. The doctor wants ONE list of all tokens, in order.

    Both lists are already sorted. Return a new sorted list with all tokens.
    Do NOT use sorted() or .sort(): walk both lists with two pointers.
    Do not change the input lists.

    Example: merge_tokens([1, 4, 9], [2, 3, 10, 12]) -> [1, 2, 3, 4, 9, 10, 12]

    Big-O target: Time O(n + m).
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 4: Exam rank list  (sorting with a key)        Level: Easy
# ---------------------------------------------------------------
def rank_list(results):
    """
    REAL LIFE: The school notice board shows names from the highest mark
    to the lowest. If two students have the same mark, the name that comes
    first in alphabetical order is shown first.

    `results` is a list of (name, marks). Return the list of NAMES in rank
    order.

    Example:
        rank_list([("Ravi", 88), ("Anu", 95), ("Kavi", 88), ("Babu", 70)])
        -> ["Anu", "Kavi", "Ravi", "Babu"]

    Big-O target: Time O(n log n).
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 5: Two gifts within budget  (hashing)          Level: Medium
# ---------------------------------------------------------------
def gift_pair(prices, budget):
    """
    REAL LIFE: You want to buy exactly TWO different gifts and spend your
    budget EXACTLY. prices[i] is the price of gift i.

    Return a tuple (i, j) with i < j and prices[i] + prices[j] == budget.
    Return None if no two gifts add up to the budget.
    In every test there is at most one answer.
    You cannot buy the same gift twice (i must be different from j).

    Example: gift_pair([500, 300, 700, 200], 1000) -> (1, 2)

    Big-O target: Time O(n). A loop inside a loop is O(n^2); instead, keep
    a dict of {price: index} for the gifts you have already seen.
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 6: Best sales streak  (sliding window)         Level: Medium
# ---------------------------------------------------------------
def best_sales_window(sales, k):
    """
    REAL LIFE: A shop owner has daily sales for a month and wants the best
    run of k days in a row (for example the best week, k = 7).

    Return the largest total of k CONSECUTIVE days.
    If k is 0 or less, or k is more than the number of days, return 0.

    Example: best_sales_window([1200, 800, 1500, 900, 2000, 700, 1100], 3) -> 4400
             (1500 + 900 + 2000)

    Big-O target: Time O(n). Do not add up k numbers again for every day:
    slide the window - add the new day and drop the oldest day.
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 7: Phones within budget  (binary search)       Level: Medium
# ---------------------------------------------------------------
def count_affordable(sorted_prices, budget):
    """
    REAL LIFE: A shopping site has phone prices sorted from low to high.
    "Show me how many phones I can buy for my budget."

    Return how many prices are less than or equal to budget.
    Use binary search (write it yourself, do not import bisect).

    Example: count_affordable([99, 199, 199, 299, 499], 199) -> 3

    Big-O target: Time O(log n). Hint: find the FIRST position whose price
    is more than budget; that position is the answer.
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 8: Reverse the train  (linked list)            Level: Medium
# ---------------------------------------------------------------
class Coach:
    """GIVEN - do not change. One coach of a train, linked to the next one."""

    def __init__(self, name):
        self.name = name
        self.next = None


def build_train(names):
    """GIVEN - do not change. ["Engine", "S1", "S2"] -> Engine -> S1 -> S2"""
    head = None
    for name in reversed(names):
        coach = Coach(name)
        coach.next = head
        head = coach
    return head


def train_names(head):
    """GIVEN - do not change. Engine -> S1 -> S2  ->  ["Engine", "S1", "S2"]"""
    names = []
    while head is not None:
        names.append(head.name)
        head = head.next
    return names


def reverse_train(head):
    """
    REAL LIFE: At the last station the train goes back the other way, so
    the coach order is reversed: the last coach becomes the first.

    `head` is the first Coach of a linked list. Reverse the links IN PLACE
    (change each coach's .next; do not create new Coach objects) and return
    the new first coach. An empty train (None) stays None.

    Example: Engine -> S1 -> S2 -> Guard   becomes   Guard -> S2 -> S1 -> Engine

    Big-O target: Time O(n), Space O(1).
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 9: Folder size  (recursion on a tree)          Level: Hard
# ---------------------------------------------------------------
def folder_size(folder):
    """
    REAL LIFE: Your computer shows how big a folder is: the total of every
    file inside it, including files inside folders inside folders.

    A folder is a dict. Each key is a name. Each value is either:
        an int   -> a file, and the int is its size in MB
        a dict   -> a sub-folder (with the same shape)

    Return the total size in MB. An empty folder is 0.

    Example:
        folder_size({"photos": {"a.jpg": 200, "trip": {"b.jpg": 300}},
                     "notes.txt": 5})                          -> 505

    Use recursion: the size of a folder = sizes of its files
    + folder_size() of each sub-folder. Tip: isinstance(value, dict).
    """
    raise NotImplementedError  # delete this line and write your code


# ---------------------------------------------------------------
# Problem 10: Fewest metro stops  (graph BFS)            Level: Hard
# ---------------------------------------------------------------
def fewest_stops(metro_map, start, end):
    """
    REAL LIFE: A metro map is a GRAPH: stations are nodes, tracks between
    neighbouring stations are edges. Find the route with the fewest stops.

    metro_map is a dict: station -> list of neighbouring stations, e.g.
        {"Airport": ["Meenambakkam"],
         "Meenambakkam": ["Airport", "Alandur"],
         ...}

    Return the number of stops (edges) on the shortest route from start to
    end. Return 0 if start == end. Return -1 if end cannot be reached, or
    if start or end is not on the map.

    Use BFS with a queue: BFS explores 1 stop away, then 2 stops away ...
    so the first time it reaches `end` is the shortest route. (DFS can find
    a longer route first.)

    Big-O target: Time O(stations + tracks).
    """
    raise NotImplementedError  # delete this line and write your code


# =====================================================================
# SELF-CHECK - run this file to test your answers. Do not edit below.
# =====================================================================
def _check_browser_back():
    cases = [([], "home"), (["back"], "home"),
             (["visit google.com", "visit youtube.com", "back", "visit swiggy.com"], "swiggy.com"),
             (["visit google.com", "visit youtube.com", "back", "visit swiggy.com", "back"], "google.com"),
             (["visit a.com", "visit b.com", "back", "back", "back"], "home")]
    for actions, expected in cases:
        got = browser_back(actions)
        assert got == expected, f"browser_back({actions}) should be {expected!r}, got {got!r}"


def _check_ticket_counter():
    cases = [(["join Arun", "join Priya", "serve", "join Ravi", "serve", "serve", "serve"],
              ["Arun", "Priya", "Ravi"]),
             ([], []),
             (["serve", "join Meena"], []),
             (["join Anu", "join Babu", "join Chitra", "serve", "serve"], ["Anu", "Babu"])]
    for events, expected in cases:
        got = ticket_counter(events)
        assert got == expected, f"ticket_counter({events}) should be {expected}, got {got!r}"


def _check_merge_tokens():
    cases = [(([1, 4, 9], [2, 3, 10, 12]), [1, 2, 3, 4, 9, 10, 12]),
             (([], [5, 6]), [5, 6]), (([7], []), [7]), (([], []), []),
             (([1, 2], [1, 2]), [1, 1, 2, 2]), (([10, 20, 30], [1, 2, 3]), [1, 2, 3, 10, 20, 30])]
    for (a, b), expected in cases:
        a_before, b_before = list(a), list(b)
        got = merge_tokens(a, b)
        assert got == expected, f"merge_tokens({a_before}, {b_before}) should be {expected}, got {got!r}"
        assert a == a_before and b == b_before, "merge_tokens must not change the input lists"


def _check_rank_list():
    cases = [([("Ravi", 88), ("Anu", 95), ("Kavi", 88), ("Babu", 70)], ["Anu", "Kavi", "Ravi", "Babu"]),
             ([], []),
             ([("Zara", 50), ("Arun", 50), ("Mani", 50)], ["Arun", "Mani", "Zara"]),
             ([("Solo", 0)], ["Solo"])]
    for results, expected in cases:
        got = rank_list(results)
        assert got == expected, f"rank_list({results}) should be {expected}, got {got!r}"


def _check_gift_pair():
    cases = [(([500, 300, 700, 200], 1000), (1, 2)), (([500, 500], 1000), (0, 1)),
             (([100, 200], 1000), None), (([], 10), None),
             (([400, 600, 800], 1200), (0, 2)), (([600, 100], 1200), None)]
    for (prices, budget), expected in cases:
        got = gift_pair(prices, budget)
        if got is not None:
            got = tuple(got)
        assert got == expected, f"gift_pair({prices}, {budget}) should be {expected}, got {got!r}"


def _check_best_sales_window():
    cases = [(([1200, 800, 1500, 900, 2000, 700, 1100], 3), 4400),
             (([100, 200, 300, 400], 2), 700), (([500], 1), 500),
             (([100, 200], 3), 0), (([], 1), 0), (([100, 200], 0), 0),
             (([300, 100, 100, 100], 1), 300), (([1, 2, 3], 3), 6)]
    for (sales, k), expected in cases:
        got = best_sales_window(sales, k)
        assert got == expected, f"best_sales_window({sales}, {k}) should be {expected}, got {got!r}"


def _check_count_affordable():
    prices = [99, 199, 199, 299, 499]
    cases = [((prices, 199), 3), ((prices, 50), 0), ((prices, 1000), 5), ((prices, 99), 1),
             ((prices, 298), 3), (([], 100), 0), (([100], 100), 1), (([100], 99), 0)]
    for (p, budget), expected in cases:
        got = count_affordable(p, budget)
        assert got == expected, f"count_affordable({p}, {budget}) should be {expected}, got {got!r}"
    big = list(range(0, 2_000_000, 2))
    got = count_affordable(big, 1_234_567)
    assert got == 617284, f"count_affordable(<1 million even numbers>, 1234567) should be 617284, got {got!r}"


def _check_reverse_train():
    assert reverse_train(None) is None, "reverse_train(None) should return None"
    head = build_train(["Engine", "S1", "S2", "Guard"])
    old_coaches = []
    node = head
    while node is not None:
        old_coaches.append(node)
        node = node.next
    new_head = reverse_train(head)
    got = train_names(new_head)
    assert got == ["Guard", "S2", "S1", "Engine"], \
        f"reversing Engine -> S1 -> S2 -> Guard should give ['Guard', 'S2', 'S1', 'Engine'], got {got}"
    assert new_head is old_coaches[-1], "reuse the same Coach objects: the old last coach must be the new head"
    assert old_coaches[0].next is None, "the old first coach (Engine) must now point to None"
    single = build_train(["Engine"])
    assert reverse_train(single) is single, "a one-coach train should return the same coach"


def _check_folder_size():
    cases = [({}, 0), ({"notes.txt": 5}, 5),
             ({"photos": {"a.jpg": 200, "trip": {"b.jpg": 300}}, "notes.txt": 5}, 505),
             ({"photos": {"a.jpg": 200, "trip": {"b.jpg": 300, "c.jpg": 150}}, "notes.txt": 5, "empty": {}}, 655),
             ({"a": {"b": {"c": {"d.txt": 7}}}}, 7)]
    for folder, expected in cases:
        got = folder_size(folder)
        assert got == expected, f"folder_size({folder}) should be {expected}, got {got!r}"


def _check_fewest_stops():
    metro = {
        "Airport": ["Meenambakkam"],
        "Meenambakkam": ["Airport", "Alandur"],
        "Alandur": ["Meenambakkam", "Ashok Nagar", "Guindy", "St Thomas Mount"],
        "St Thomas Mount": ["Alandur"],
        "Ashok Nagar": ["Alandur", "Vadapalani"],
        "Vadapalani": ["Ashok Nagar", "Koyambedu"],
        "Koyambedu": ["Vadapalani", "Egmore"],
        "Egmore": ["Koyambedu", "Central"],
        "Guindy": ["Alandur", "Saidapet"],
        "Saidapet": ["Guindy", "Teynampet"],
        "Teynampet": ["Saidapet", "Central"],
        "Central": ["Teynampet", "Egmore"],
        "Washermanpet": [],
    }
    cases = [("Airport", "Central", 6), ("Airport", "Airport", 0), ("Guindy", "Vadapalani", 3),
             ("Koyambedu", "Teynampet", 3), ("Airport", "Washermanpet", -1), ("Airport", "Bandra", -1),
             ("Bandra", "Airport", -1)]
    for start, end, expected in cases:
        got = fewest_stops(metro, start, end)
        assert got == expected, f"fewest_stops(metro, {start!r}, {end!r}) should be {expected}, got {got!r}"


CHECKS = [
    ("1. Browser back button", _check_browser_back),
    ("2. Railway ticket counter", _check_ticket_counter),
    ("3. Merge two token counters", _check_merge_tokens),
    ("4. Exam rank list", _check_rank_list),
    ("5. Two gifts within budget", _check_gift_pair),
    ("6. Best sales streak", _check_best_sales_window),
    ("7. Phones within budget", _check_count_affordable),
    ("8. Reverse the train", _check_reverse_train),
    ("9. Folder size", _check_folder_size),
    ("10. Fewest metro stops", _check_fewest_stops),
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
