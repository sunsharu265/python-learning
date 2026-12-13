---
name: practice-set
description: Create a set of real-life practice problems for any topic or subtopic in the learner's programming curriculum (Python, OOPS, DSA, Git, MySQL, HTTP, REST API, Linux, Testing, Customer Discovery), graded easy to hard, saved under learning/ - with an automatic self-check runner for Python, OOPS and DSA problems. Use this whenever the user asks for practice, exercises, assignments, problems, questions, a test, a quiz, interview questions or revision on a topic ("give me 10 problems on dictionaries", "more JOIN practice", "test me on Git"), even if they only say "practice".
---

# Make a practice set

Practice is where the learner actually becomes a programmer, so the problems
should feel like work they could be paid to do, not textbook puzzles. Each one
starts from a daily-life situation (an electricity bill, a train booking, a
Swiggy order, a school marks register) and asks for one clear output.

## 1. Pick the scope

- Read `CLAUDE.md` and the topic's `learning/<NN_topic>/README.md` to see which
  subtopics the learner has covered. Use only those concepts, plus earlier topics.
- Read the existing `practice_problems.*` file in that folder, if there is one,
  so the new set does not repeat its problems.
- Default to 8-10 problems: about 3 easy, 4 medium, 3 hard. The last problem
  should combine two or more subtopics.

## 2. Choose the format by topic

| Topic | File | Format |
|-------|------|--------|
| Python, OOPS, DSA, Testing | `practice_<subtopic>.py` | Function or class stubs plus a self-check runner |
| HTTP, REST API | `practice_<subtopic>.py` | Stubs that call `learning/06_http/shop_server.py`, plus a self-check runner |
| MySQL | `practice_<subtopic>.sql` | Schema and seed data at the top, numbered business questions as comments |
| Git, Linux | `practice_<subtopic>.md` | Scenario, commands to try, what you should see, a "check yourself" question |
| Customer Discovery | `practice_<subtopic>.md` | Scenarios and worksheets to fill in |

For `.py` sets, copy the problem shape and the `SELF-CHECK` block (the `CHECKS`
list and `run_self_check()`) from `learning/01_python/practice_problems.py`, so
every practice file in the repo behaves the same: `[TODO]` until solved, then
`[PASS]` or `[FAIL]` with a message that names the input, the expected value and
what the learner got.

Each problem has:
- a title, the concept it tests, and a level (Easy / Medium / Hard),
- the real-life scenario with exact rules and numbers,
- at least one example input and output,
- for DSA, a request to write the Big-O of the solution in a comment.

## 3. Verify the checks

A wrong check teaches the wrong thing, so verify every self-check file:
1. Run the blank file: every problem must print `[TODO]`, with no `[ERROR]`.
2. Write reference solutions in a copy of the file in the scratchpad directory,
   never in the repo, and run it: it must score full marks. If it does not, fix
   the check.

For `.sql`, re-read the schema for syntax errors (foreign-key order, commas,
quotes) and make sure the seed data gives every question an interesting answer.
Include NULLs and an empty group where they matter.

Every SQL practice set lives in its own database, so it can't overlap with the
learner's real databases (`sampleEcomDB`, `ktkcompany`, `sharucollege`). Start the
file with `CREATE DATABASE IF NOT EXISTS <name>_practice;` and `USE <name>_practice;`,
or reuse `learning_shop` for Learning Shop problems. Add a new database name to the
Databases table in `CLAUDE.md`.

## 4. Hand it over

Save the file in `learning/<NN_topic>/`, add it to the topic README's Practice
section, and reply with: the file path, how to run it, the problem list (title
and level), and a reminder that `/review-practice` will review the answers.
Don't include solutions in the reply.
