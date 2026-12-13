---
name: teach-lesson
description: Teach the learner the next subtopic of their programming curriculum (Python, OOPS, DSA, Git, MySQL, HTTP, REST API, Linux, Testing, Customer Discovery) by writing a runnable beginner lesson file under learning/ in this repo's format - real-life idea, labelled syntax, sample code, common mistakes, real-life practice problems. Use this whenever the user wants to learn, start, continue or understand a topic or subtopic ("teach me status codes", "next lesson", "start REST API", "explain JOINs with examples", "what is a cookie"), even if they never say the word "lesson".
---

# Teach a lesson

The learner is a beginner working through the curriculum in `CLAUDE.md`. They
learn best when a concept is tied to something from daily life before they see
code, and when they can run every example and match each output line with the
line that made it. A lesson that fails to run costs their trust, so every lesson
is run before you hand it over.

## 1. Find where they are

- Read the curriculum table in `CLAUDE.md` and the topic's `learning/<NN_topic>/README.md`.
- If they named a subtopic, teach that one. If they said "next", take the first
  subtopic in the README table that has no lesson file yet.
- If the topic folder has no subtopic table yet, write it first: 6 to 12 subtopics,
  each with a real-life example and its key syntax.

## 2. Match the existing tone

Read one existing lesson in the same folder (or `OOPS/01_classes_and_objects.py`
if the folder is empty) and copy its voice: short sentences, simple English,
Indian daily-life examples (chai shop, train ticket, ATM, Swiggy, school marks),
names like Priya, Arun, Meena.

## 3. Write the lesson file

Save it as `learning/<NN_topic>/<NN>_<subtopic>.py`, numbered in study order.
Use `.sql` for MySQL and `.md` for Git, Linux and Customer Discovery, keeping the
same sections.

```python
"""
LESSON <N>: <TITLE IN CAPS>
===========================

REAL LIFE IDEA
--------------
<One everyday situation that maps onto the concept, then a small table that
 maps each part of the situation to each part of the concept.>

SYNTAX
------
<The general form, with every part labelled underneath it.>

HOW TO RUN
----------
    python learning/<NN_topic>/<file>
"""

# ---------------------------------------------------------------
# Example 1: <simplest possible case>
# ---------------------------------------------------------------
<code with a comment on every non-obvious line; show expected output in comments>

# ---------------------------------------------------------------
# Example 2..4: <building up to a realistic use>
# ---------------------------------------------------------------

# ---------------------------------------------------------------
# COMMON MISTAKES
# ---------------------------------------------------------------
<2-3 beginner mistakes: what it looks like, what error you get, how to fix>

# ===============================================================
# PRACTICE ASSIGNMENTS  (write answers in learning/<NN_topic>/my_solutions/)
# ===============================================================
# 1. (Easy) <real-life task>
# ...
# 5. (Hard) <real-life task that combines this lesson with earlier ones>
# 6. THINK AND WRITE (no code): <a question that checks understanding>
```

Guidelines that keep lessons useful:
- 3 to 5 examples, each one step harder than the last. The last should look like
  something a real program would do.
- Never include practice solutions in the file, because the learner learns by
  struggling first. Hints are fine when a problem has a known trap.
- Plain ASCII output only, because the Windows console can fail on emoji.
- Standard library first; `requests` is installed. HTTP and REST lessons call the
  local server in `learning/06_http/shop_server.py` (`start_in_background()`), so
  they work offline and give the same output every time.
- Passwords come from environment variables, and SQL uses `%s` parameters.
- Database lessons never touch the learner's own databases (`sampleEcomDB`,
  `ktkcompany`, `sharucollege`) or the code in `eCommerceDBconnection/`. Use the
  Learning Shop (`learning_shop`, through `learning/shop_project/db.py`), or a new
  `<name>_practice` database that the lesson creates with `CREATE DATABASE IF NOT EXISTS`
  and `USE` at the top. Add any new database name to the Databases table in `CLAUDE.md`.

## 4. Run it

Run `python learning/<NN_topic>/<file>` from the repo root (for `.sql`, check the
syntax carefully; for `.md`, try any commands you can). Fix anything that fails,
and make sure the expected output written in comments matches what really prints.

## 5. Update the trackers

- Add or update the row for this lesson in the topic `README.md` table.
- If this finishes a topic, update the Status columns in `CLAUDE.md` and
  `learning/README.md`.

## 6. Reply briefly

Don't paste the lesson into chat; it is in the file. Reply with:
- the real-life idea in 1-2 lines,
- the command to run it,
- which practice problem to start with, and that `/review-practice` will check it.
