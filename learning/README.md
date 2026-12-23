# Learning Roadmap - Foundation

Ten topics, studied in order. Each topic is split into small subtopics, and each
subtopic is taught the same way: **real-life idea -> syntax -> sample code ->
common mistakes -> practice problems**.

| # | Topic | Status | Folder | After this you can... |
|---|-------|--------|--------|-----------------------|
| 1 | Python | Done | [01_python](01_python/) | write programs with variables, loops, functions, files |
| 2 | OOPS | Done | [02_oops](02_oops/) | model real things as classes and objects |
| 3 | DSA | Done | [03_dsa](03_dsa/) | pick the right data structure and solve problems fast |
| 4 | Git | Done | [04_git](04_git/) | save, share and undo your work safely |
| 5 | MySQL | Done | [05_mysql](05_mysql/) | store and query data in tables |
| 6 | HTTP | **Next** | [06_http](06_http/) | understand how browsers and servers talk |
| 7 | REST API | Upcoming | [07_rest_api](07_rest_api/) | build and use web APIs |
| 8 | Linux Commands | Upcoming | [08_linux](08_linux/) | work on servers from the terminal |
| 9 | Testing | Upcoming | [09_testing](09_testing/) | prove your code works, automatically |
| 10 | Customer Discovery | Upcoming | [10_customer_discovery](10_customer_discovery/) | find out what real users need before you build |

## What is inside each topic folder

| File | What it is |
|------|------------|
| `README.md` | The subtopic list with real-life examples, a syntax cheat sheet, and final projects |
| `01_xxx.py`, `02_xxx.py` ... | Lessons, in study order (topics in progress) |
| `practice_problems.*` | Real-life problems to revise a finished topic |
| `my_solutions/` | **Your** answers. Create this folder yourself |

## How to study one subtopic

1. **Read** the docstring at the top of the lesson: the real-life idea and the syntax.
2. **Run** it from the repo root and match each output line with the code:
   ```
   python learning/06_http/01_what_is_http.py
   ```
3. **Change** one thing (a value, a URL, a name) and run it again. Predict the
   output before you press Enter.
4. **Solve** the practice problems at the bottom in `my_solutions/`.
5. **Ask for a review**: type `/review-practice` and name your file.
6. **Commit** your work with Git (that is topic 4 practice too).

## Guides

| Guide | Read it when |
|-------|--------------|
| [HOW_PRACTICE_FILES_WORK.md](HOW_PRACTICE_FILES_WORK.md) | Before your first practice file: the steps, and what `[TODO]`/`[FAIL]`/`[ERROR]`/`[PASS]` mean |
| [weekly_plans/](weekly_plans/) | Every Monday: the plan for the week |
| [recap_project/README.md](recap_project/README.md) | After a block of topics: rebuild it from memory in your own Git repository |

## How to use the practice problem files

The Python, OOPS and DSA practice files check your answers for you:

```
mkdir learning/01_python/my_solutions
copy learning/01_python/practice_problems.py learning/01_python/my_solutions/
python learning/01_python/my_solutions/practice_problems.py
```

Each problem shows `[TODO]` until you write it, then `[PASS]` or `[FAIL]` with the
reason. Keep going until you see `Score: 10/10`.

## The thread project - Learning Shop

One online shop grows with every topic: [shop_project/](shop_project/README.md).
It has **its own folder and its own MySQL database, `learning_shop`**, so it never
overlaps with your earlier work:

| | Your earlier work (never changed) | Learning Shop (new) |
|---|---|---|
| Folder | `OOPS/ecommerce/`, `eCommerceDBconnection/` | `learning/shop_project/` |
| Database | `sampleEcomDB` (and `ktkcompany`, `sharucollege`) | `learning_shop` |
| Tables | `products` | `products`, `customers`, `orders`, `order_items` |

The MySQL practice uses one more separate database, `food_delivery_practice`.

| Topic | What the Learning Shop gets |
|-------|-----------------------------|
| MySQL + OOPS (revision) | CRUD for products, orders in one transaction, model classes |
| Git (revision) | One branch per feature, pull requests |
| HTTP + REST API | A web API: `GET /products`, `POST /orders` |
| Linux | The API running on Linux, a backup script |
| Testing | Automatic tests on a separate test database, `learning_shop_test` |
| Customer Discovery | Talking to real shop owners to decide what to build next |

## Skills to use (type these in Claude Code)

| Skill | Use it when |
|-------|-------------|
| `/teach-lesson` | "teach me the next subtopic", "start REST API" |
| `/practice-set` | "give me more problems on JOINs" |
| `/review-practice` | "check my solution in my_solutions/lesson03.py" |
| `/code-review` | before you commit a change |
| `/run` | to run a program and see it working |
