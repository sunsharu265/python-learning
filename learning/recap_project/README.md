# Recap project - your own Shop API, in your own Git repository

> Start this **after** `shop_project/practice_week1.py` shows `Score: 10/10` and you have
> done Steps 1-5 of `06_http/how_to_test_http_methods_locally.md`.

## Why a recap in a separate repository

In `pythonLearning` the lessons, examples and examiners were there to help you. Here you
start from an **empty folder** and build it again from memory:

- **Your mistakes show what you really know.** Whatever you can't rebuild from memory is
  what to revise. That's why you keep a mistakes diary (`MISTAKES.md`, below).
- **It's real Git practice**, not exercises: a branch per feature, small commits, pull
  requests, a review, a merge.
- **It goes on your GitHub profile.** A clean project with a good README is the first
  thing a client or employer looks at.

What you build: a small shop **API**, a program that lets other programs do CRUD on
products over HTTP:

```
client.py / browser / curl  --- GET /products/2 --->  server.py  --- SELECT ... --->  MySQL
                            <--- 200 + JSON --------             <--- the row ------  (recap_shop)
```

It joins your three topics: Python (the code), MySQL (the data) and HTTP (the door).

## Part 1 - Revisit Git first (about 30 minutes a day)

Redo these exercises from [04_git/practice_exercises.md](../04_git/practice_exercises.md),
in the `Desktop\git-practice` folder, typing every command yourself:

| Day | Exercises | You will need them for |
|-----|-----------|------------------------|
| 1 | 1 init, 2 add + commit | Part 2, step 3 |
| 2 | 3 diff, 4 log + show | Checking your work before every commit |
| 3 | 5 branches, 6 merge | One branch per milestone |
| 4 | 7 merge conflict, 8 .gitignore | Keeping `.env` (your password) out of GitHub |
| 5 | 9 restore, 10 revert vs reset | Undoing a mistake safely |
| 6 | 12 push, fetch, pull | Part 2, step 6 |

Can you answer every "Check yourself" question without looking? Then you're ready.

## Part 2 - Create the repository (once)

Use **Git Bash** for all commands.

1. **A GitHub account of your own.** Sign up at <https://github.com> if you don't have
   one. It becomes your portfolio, so pick a professional username (your name, not a
   nickname).

2. **A folder OUTSIDE `pythonLearning`**, so it's never a repository inside a repository:
   ```
   cd ~/Desktop
   mkdir shop-api
   cd shop-api
   git init -b main
   ```

3. **Tell Git who you are, for this repository only.** Leave out `--global`: on a shared
   laptop, `--global` would change the name on your teacher's commits too.
   ```
   git config user.name "Your Name"
   git config user.email "the-email-you-used-on-github@example.com"
   ```

4. **The first files:**
   - `README.md`: one line for now, `# Shop API - CRUD over HTTP with Python and MySQL`
   - `.gitignore`, with these two lines:
     ```
     .env
     __pycache__/
     ```

5. **The first save point:**
   ```
   git add README.md .gitignore
   git commit -m "Start shop-api: README and .gitignore"
   git log --oneline
   ```

6. **Put it on GitHub.**
   - On github.com click **New repository**, name it `shop-api`, leave it **empty** (no
     README, no .gitignore), and click **Create**.
   - Copy the HTTPS address it shows, then:
     ```
     git remote add origin https://github.com/<your-username>/shop-api.git
     git push -u origin main
     ```
   - On a shared laptop, Git may already be signed in as your teacher. Add your teacher
     as a collaborator (**Settings -> Collaborators**) so the push works either way. You
     need a reviewer anyway (Part 4).

7. **Refresh the GitHub page.** Your two files are there.

## Part 3 - Build it in 7 small milestones

For **every** milestone, follow the same Git routine:

```
git checkout main
git pull
git checkout -b m3-products-crud      # one branch per milestone
# ... write code, run it, and commit small steps:
git add <files>
git commit -m "Add get_product and list_products"
git push -u origin m3-products-crud
# then open a Pull Request on GitHub, get it reviewed, and merge it
```

**Rule: write from memory first.** Look back at `pythonLearning` only after 20 minutes of
being stuck, and write every look in `MISTAKES.md`.

| # | Milestone | Your files | Done when |
|---|-----------|------------|-----------|
| M1 | Database | `schema.sql` creating the database **`recap_shop`** with `products`, `customers`, `orders`, `order_items` | Runs twice in Workbench without errors. Then compare it with `learning/shop_project/schema.sql`, and log the differences you missed. |
| M2 | Connection | `db.py`, `.env.example` (no real password), `requirements.txt` | `python db.py` connects to `recap_shop` and prints the row count of each table. The password comes from `.env` or an environment variable, never from the code. |
| M3 | Products CRUD | `products_crud.py`: `list_products(category=None)`, `get_product(product_id)`, `add_product(...)`, `update_product(product_id, **changes)`, `delete_product(product_id)`, all returning dicts | A small `try_crud.py` calls each function and prints sensible results. |
| M4 | Server: read | `server.py` with `GET /products` and `GET /products/<id>`. Use the starter code below. | Browser shows `/products`; `/products/99` gives 404 |
| M5 | Server: write | `POST`, `PATCH`, `DELETE` in `server.py` (table below) | Every row of the table below gives its status code |
| M6 | Client | `client.py`: calls every endpoint with `requests` and prints method, path and status | One run prints the whole story, create to delete |
| M7 | Orders (stretch) | `POST /orders` in one transaction, `POST /orders/<id>/cancel` | An order with too little stock gives 400 and saves nothing |

### The API you are building (M4-M5)

| Method | Path | Body (JSON) | Success | Errors |
|--------|------|-------------|---------|--------|
| GET | `/products` | - | 200 + list | - |
| GET | `/products?category=Books` | - | 200 + filtered list | - |
| GET | `/products/<id>` | - | 200 + one product | 404 no such product |
| POST | `/products` | `{"product_name": "Pen", "category": "Stationery", "price": 20, "stock": 100}` | **201** + the new product | 400 missing or bad field; 409 name already exists |
| PATCH | `/products/<id>` | `{"price": 25}` | 200 + updated product | 400 bad field; 404 |
| DELETE | `/products/<id>` | - | **204**, empty body | 404; 409 the product is in an order |

Status codes come from lesson 4 (`06_http/04_status_codes.py`). **409 Conflict** means
"your request is fine, but it clashes with what's already saved".

### Starter code for `server.py` (M4)

This handles the HTTP plumbing so you can focus on the CRUD. It works as written. Read
every line and make sure you understand it before you add to it.

```python
"""
server.py - my shop's HTTP server: CRUD over HTTP.
Run:   python server.py      then open http://127.0.0.1:8000/products
"""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

import products_crud          # YOUR file: list_products(), get_product(product_id), ...

HOST, PORT = "127.0.0.1", 8000


class ShopHandler(BaseHTTPRequestHandler):

    def send_json(self, status, data):
        """Send a status code and a JSON body back to the client."""
        body = json.dumps(data, default=str).encode("utf-8")   # default=str: Decimal/dates -> text
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def read_json(self):
        """Read the JSON body the client sent (for POST and PATCH)."""
        length = int(self.headers.get("Content-Length") or 0)
        return json.loads(self.rfile.read(length) or b"{}")

    def do_GET(self):
        parts = [p for p in self.path.split("?")[0].split("/") if p]   # "/products/2" -> ["products", "2"]
        if parts == ["products"]:
            self.send_json(200, products_crud.list_products())
        elif len(parts) == 2 and parts[0] == "products" and parts[1].isdigit():
            product = products_crud.get_product(int(parts[1]))
            if product is None:
                self.send_json(404, {"error": f"No product with id {parts[1]}"})
            else:
                self.send_json(200, product)
        else:
            self.send_json(404, {"error": "Nothing here"})

    # YOUR TURN: do_POST, do_PATCH and do_DELETE, using the same pattern.


if __name__ == "__main__":
    print(f"Shop API open at http://{HOST}:{PORT}/products   (press Ctrl+C to stop)")
    HTTPServer((HOST, PORT), ShopHandler).serve_forever()
```

Things to notice:
- Until you write `do_POST`, a POST gets **501 Not Implemented**: the server has no code
  for that method yet.
- The terminal running the server prints one line per request, for example
  `"GET /products/99 HTTP/1.1" 404 -`.
- `?category=Books` is ignored so far (`split("?")[0]` cuts it off). Making it work is
  part of M4: look at `parse_qs` in lesson 2.
- Compare with `learning/06_http/shop_server.py`, which is the same idea with more
  endpoints.

## Part 4 - Learning from mistakes

### MISTAKES.md - your mistakes diary

Create it in M1 and add an entry **every time** something goes wrong or you have to
look something up:

```markdown
## 2026-12-21 - M3 products CRUD
- What I did: called cursor.execute(...) for INSERT, then closed the program
- What happened: the product was not in the table
- Why: I forgot conn.commit()
- Fix: conn.commit() after every INSERT / UPDATE / DELETE
- Lesson: no commit = no save
- Looked at: learning/shop_project/practice_week1.py tools section
```

After a month, this file shows clearly how much you've grown. Commit it like code.

### Git is your safety net

| Situation | Command |
|-----------|---------|
| "What did I change?" | `git diff` |
| "My change broke it; get back the last saved version of this file" | `git restore server.py` |
| "Save a point before I try something risky" | `git commit -am "Working before trying X"` |
| "That commit was wrong, and it's already pushed" | `git revert <commit-id>` |
| "Show my diary of save points" | `git log --oneline --graph` |

## Part 5 - Reviews

- **Pull requests:** your teacher reads each PR on GitHub, comments on lines, and you
  fix them in new commits on the same branch. This is exactly how teams work.
- **Deeper review:** your teacher can open your `shop-api` folder in Claude Code and run
  `/review-practice` on any file.

## Finished when

- [ ] All 7 milestones merged into `main` through pull requests (M7 optional)
- [ ] `client.py` runs from start to end with the expected status codes
- [ ] `README.md` explains what it is, how to set it up (database, `.env`, `pip install`),
      how to run it, and the API table
- [ ] `MISTAKES.md` has at least 10 entries
- [ ] No real password anywhere in the repository's history:
      `git log -p | grep -i password` shows only code like `os.getenv("DB_PASSWORD")`
      and the placeholder in `.env.example`
