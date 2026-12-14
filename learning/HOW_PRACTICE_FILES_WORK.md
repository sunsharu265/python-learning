# How the practice files work

The practice files check your answers for you. You write a small piece of code, run the
file, and it tells you right away whether your answer is correct. You don't need Claude
or the internet for this.

## What is inside a practice file

Every self-checking practice file has three parts, from top to bottom:

```
+--------------------------------------------------------------+
| 1. INSTRUCTIONS   how to use the file (the text at the top)  |
+--------------------------------------------------------------+
| 2. PROBLEMS       10 functions for YOU to finish:            |
|                                                              |
|    def electricity_bill(units):                              |
|        """ the story, the rules, an example """             |
|        raise NotImplementedError   <- you replace this line  |
+--------------------------------------------------------------+
| 3. SELF-CHECK     the "examiner": tests your functions       |
|    # SELF-CHECK - ... Do not edit below.                     |
+--------------------------------------------------------------+
```

- **Parts 1 and 2 are yours to read and change.**
- **Part 3 is the examiner. Never change it.** Changing the examiner to get a PASS is
  like correcting your own exam paper.

## The steps

### Once per topic: make your own copy

Keep the original clean, so you can start again any time. In the VS Code terminal,
from the `pythonLearning` folder (example for Python):

```
mkdir learning/01_python/my_solutions
copy learning/01_python/practice_problems.py learning/01_python/my_solutions/
```

### Every time you practise

1. **Open your copy**: `learning/01_python/my_solutions/practice_problems.py`.
2. **Pick ONE problem.** Read its story, its rules and its example.
3. **Solve the example by hand first**, on paper. If you can't do it by hand, you can't
   tell the computer how to do it.
4. **Delete the line** `raise NotImplementedError  # delete this line ...` and write your
   code in its place.
5. **Run the file:**
   ```
   python learning/01_python/my_solutions/practice_problems.py
   ```
6. **Read your problem's line** (see the next section).
7. **Fix and run again** until it says `[PASS]`. Then go to the next problem.

You are done with the topic when the last line says `Score: 10/10`.

## Reading the results

These are real outputs from problem 1 (the electricity bill):

| You see | It means | What to do |
|---------|----------|------------|
| `[TODO]  1. Electricity bill` | You haven't written this one yet. The `raise NotImplementedError` line is still there. | Delete that line and write your code. |
| `[FAIL]  1. Electricity bill -> electricity_bill(250) should be 450, got 300` | Your code runs, but gives a wrong answer. The message shows the **input** (250), the **right answer** (450) and **your answer** (300). | Work out that exact input by hand. Where does your code do something different? |
| `[ERROR] 1. Electricity bill -> NameError: name 'unit' is not defined` | Your code crashed. The message names the error. Here it's a typo: `unit` instead of `units`. | Find the word from the message in your code. |
| `[PASS]  1. Electricity bill` | Correct, for every test input. | Next problem! |

At the end you see your score, for example `Score: 1/10`.

A `[FAIL]` is good news: the examiner just showed you the exact input where your
thinking and the computer's disagree. That is the fastest way to learn.

## What the examiner does inside

You don't need to understand this to use the files, but it's simple. For each problem,
the examiner has a list of test inputs with the right answers:

```python
def _check_electricity_bill():
    for units, expected in [(150, 100), (0, 0), (100, 0), (200, 200),
                            (250, 450), (500, 1700), (600, 2500)]:
        got = electricity_bill(units)                  # calls YOUR function
        assert got == expected, f"electricity_bill({units}) should be {expected}, got {got!r}"
```

Then it runs every check and sorts the result:

| What happened | Result |
|---------------|--------|
| Your function still raises `NotImplementedError` | `[TODO]` |
| An `assert` was false: your answer differs from the expected one | `[FAIL]` and the message |
| Any other error happened inside your function | `[ERROR]` and the error name |
| Every test input gave the right answer | `[PASS]` |

The tests include tricky inputs on purpose: 0, an empty list, and values exactly on a
boundary (100 units, 200 units). Passing the example in the problem isn't enough; your
code must work for every case.

This is called **automatic testing**. In topic 9 (Testing) you'll write examiners like
this yourself.

## The different kinds of practice

| Where | File | How it checks |
|-------|------|---------------|
| Python, OOPS, DSA | `practice_problems.py` | Exactly as above |
| HTTP | `06_http/practice_problems.py` | The same, and it **opens the chai shop server by itself** before checking |
| Learning Shop (MySQL) | `shop_project/practice_week1.py` | The same, and before **every** problem it builds a fresh test database (`learning_shop_test`) with the same sample data. Your real data is never changed. Needs MySQL running and `$env:DB_PASSWORD` set. |
| MySQL questions | `05_mysql/practice_problems.sql` | No examiner. Run your queries in MySQL Workbench and check the results against the sample data. Write answers in `my_solutions/answers.sql`. |
| Lessons | `06_http/01_...py` and the others | No examiner. The practice questions are at the bottom of each lesson; answers go in `my_solutions/`. |
| Git | `04_git/practice_exercises.md` | No examiner. Type the commands, compare with "You should see", and answer "Check yourself" in `my_solutions/answers.md`. |

For everything without an examiner, your teacher checks your answers.

## Golden rules

1. **One problem at a time.** Run the file after every few lines you write.
2. **Never edit below the `SELF-CHECK` line.**
3. **Use `print()` to see inside.** If a `[FAIL]` confuses you, add
   `print("units =", units, "bill =", bill)` inside your function, run again, and watch
   the numbers. Remove the prints when it passes.
4. **The 20-minute rule.** Stuck for 20 minutes on one problem? Write down what you
   tried, skip to the next problem, and ask your teacher later. Being stuck is normal;
   staying stuck alone is a waste of time.
5. **Don't search for the answer.** Searching for a concept is fine ("python dictionary
   get"); copying a full solution teaches nothing.

## Getting a review

When a topic says `Score: 10/10`, show your teacher the file. Your teacher can review it
with Claude (`/review-practice`), which looks at more than correct answers: names,
repeated code, and cases the tests didn't cover.

## When something goes wrong

| You see | Why | Fix |
|---------|-----|-----|
| `python: can't open file ...` | You're not in the `pythonLearning` folder, or the path is wrong | Run `cd` to `pythonLearning`, then use the full path from the steps above |
| `ModuleNotFoundError: No module named 'requests'` (or `mysql`) | A library isn't installed | `pip install requests` or `pip install mysql-connector-python` |
| `IndentationError` | The spaces at the start of a line are wrong | Each line inside a `def`, `if` or `for` starts 4 spaces further right than that line |
| A red `Traceback` and **no** `[TODO]`/`[PASS]` lines at all, ending in `SyntaxError` | A typo (a missing `:`, bracket or quote) stops the whole file before the examiner can start | The message names the line number: fix that line |
| `Could not prepare the test database` (Learning Shop) | MySQL isn't running, or the password isn't set | Start MySQL, then `$env:DB_PASSWORD = "..."` in the same terminal window |
| You changed the original file by mistake | - | `git restore learning/01_python/practice_problems.py` brings it back |
