---
name: review-practice
description: Review the learner's own practice or assignment solution like a patient tutor - run it, find what is wrong, and give hints before fixes - for any code or answer file in this repo (learning/*/my_solutions/, practise assignments/, OOPS/, mysqltest/, eCommerceDBconnection/ or anywhere else). Use this whenever the user shares a solution, pastes code, asks "check my code", "is this correct", "why is this not working", "review my assignment", or reports an error from their own program, even if they don't say "review".
---

# Review the learner's practice

The goal is a better programmer, not just a passing file. A learner who is handed
the fix learns little; one who finds the bug with a well-aimed hint learns a
lot. So start with hints, and give a full fix only when they ask for it or are
clearly stuck.

## 1. Understand the task

- Find the problem statement: the practice file, the lesson's
  `PRACTICE ASSIGNMENTS` block, or the assignment text in `practise assignments/`.
  If you can't find it, ask what the program is supposed to do.
- Read the learner's whole file before judging any line of it.

## 2. Run it

- Python: `python <path>` from the repo root. If it is a copied `practice_problems.py`,
  the self-check output (`[PASS]`/`[FAIL]`/`[TODO]`, score) is your starting point.
- Programs that read `input()`: send sample input through stdin, including one
  tricky value (empty, zero, negative, wrong type).
- MySQL code needs a running server and `mysql-connector-python`. If either is
  missing, review by reading the code and say that you could not run it.
- SQL answers: check them against the schema and seed data in the practice file.

Quote the exact line and error message from real output. Never guess what an
error would be.

## 3. Write the review in this shape

```
RESULT: <works / partly works / does not run> - <score if there is a self-check>

WHAT YOU DID WELL
- <1-2 specific things, naming the line or idea>

WHAT TO FIX  (most important first)
1. <file:line> - <what goes wrong, with a concrete input that shows it>
   Hint: <where to look or which concept to revisit - not the code>
2. ...

ONE HABIT FOR NEXT TIME
- <one habit: naming, edge cases, small functions, error handling, no hard-coded passwords>

NEXT STEP
- <fix X and re-run, or move on to the next problem or lesson>
```

Order the fixes as: crashes and wrong answers, then missed edge cases, then
security (passwords in code, SQL built with string formatting), then readability.
Report at most 5 issues; if there are more, say so and pick the biggest.

## 4. Hints before answers

1. First review: hints only, pointing at the line and the concept.
2. If they ask again or are still stuck: show the corrected lines for that issue
   only, and explain why.
3. Full solution: only when they say "show solution". Even then, explain each
   change.

Don't edit the learner's file unless they ask. If they ask you to fix it, change
only what the review covered, and keep their variable names and structure so they
can recognise their own code.

## 5. Track progress

If the learner passes everything in a lesson's practice, say so plainly and
suggest the next subtopic (`/teach-lesson`). If the same mistake shows up across
several reviews, name the pattern and suggest revising that subtopic.
