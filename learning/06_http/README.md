# 6. HTTP - the language browsers, apps and servers use to talk

> Status: **Next - in progress.** Study the lessons in order, run each one, then solve its practice assignments.

## Why it matters (real life)

Every time you open Swiggy, check a PNR on IRCTC or scroll Instagram, your phone
sends HTTP requests and gets HTTP responses back. REST APIs (topic 7), testing web
apps (topic 9) and running servers on Linux (topic 8) all build on this. Once you
understand one request and one response, the whole web stops being magic.

## Start here: build a simple API (backend only, test with Postman)

Before the lessons, go through the two small samples in [httplocaltest/](httplocaltest/).
Each one is a server you start in a terminal and then call from the Postman desktop app.
There is no HTML: they answer in JSON, like real backend APIs.

| # | File | What it shows | Port | Run |
|---|------|---------------|------|-----|
| 1 | [server.py](httplocaltest/server.py) | A minimal API: GET `/`, GET `/menu`, POST `/greet`, 404 and 400 | 8100 | `python learning/06_http/httplocaltest/server.py` |
| 2 | [crud.py](httplocaltest/crud.py) | Create, Read, Update, Delete menu items with POST, GET, PUT, DELETE | 8200 | `python learning/06_http/httplocaltest/crud.py` |

The top of each file lists the Postman requests to send, in order, with the response you
should get. Press `Ctrl+C` in the terminal to stop the server.

## The chai shop server

All lessons talk to a small pretend shop that runs **on your own computer**:
[shop_server.py](shop_server.py). Each lesson starts it automatically, so everything
works offline and gives the same answers every time. To explore it in a browser:

```
python learning/06_http/shop_server.py
```

Then open <http://127.0.0.1:8765/>, and press `Ctrl+C` in the terminal to close it.
The top of `shop_server.py` lists every address (endpoint) the shop understands.

## Subdivisions

| # | Lesson | Subtopic | Real-life example | Key syntax |
|---|--------|----------|-------------------|------------|
| 1 | [01_what_is_http.py](01_what_is_http.py) | Client, server, request, response | Ordering at a chai shop counter | `requests.get(url)`, `socket`, `http.client` |
| 2 | [02_urls.py](02_urls.py) | Parts of a URL, query strings, encoding | A full courier address | `urlparse`, `parse_qs`, `urlencode`, `params=` |
| 3 | [03_http_methods.py](03_http_methods.py) | GET, POST, PUT, PATCH, DELETE; safe and idempotent | View / new / replace / change / cancel an order; lift button vs Pay button | `requests.post(url, json=...)` |
| 4 | [04_status_codes.py](04_status_codes.py) | 2xx, 3xx, 4xx, 5xx; redirects | Courier tracking updates | `status_code`, `raise_for_status()`, `history` |
| 5 | [05_headers_and_body.py](05_headers_and_body.py) | Headers, Content-Type, JSON vs form, Authorization | The envelope and the letter | `headers=`, `json=` vs `data=`, `.json()` |
| 6 | [06_cookies_and_sessions.py](06_cookies_and_sessions.py) | Stateless HTTP, cookies, sessions | Hospital token slip and register | `Set-Cookie`, `requests.Session()` |
| 7 | [07_https_and_security.py](07_https_and_security.py) | HTTPS, TLS, certificates | Postcard vs sealed envelope; Aadhaar issued by the government | `ssl.create_default_context()`, `verify=True` |
| 8 | [08_what_happens_when_you_type_a_url.py](08_what_happens_when_you_type_a_url.py) | DNS, TCP, TLS, HTTP, rendering (interview favourite) | Calling a friend from your contacts | `socket.getaddrinfo`, `create_connection` |

Run any lesson from the repo root:

```
python learning/06_http/01_what_is_http.py
```

Lesson 7 and parts of lesson 8 use the internet; they print `Skipped` when you are offline.

## Syntax cheat sheet

### A request and a response are plain text
```
GET /menu?category=tea HTTP/1.1      <- METHOD  PATH(+query)  VERSION
Host: 127.0.0.1:8765                 <- headers "Name: value"
Accept: application/json
                                     <- empty line ends the headers
                                     <- body (empty for GET)

HTTP/1.1 200 OK                      <- VERSION  STATUS  REASON
Content-Type: application/json
Content-Length: 74

{"id": 1, "name": "Masala Chai"}     <- body
```

### URL
```
https://www.swiggy.com:443/search?query=biryani&veg=true#results
scheme   host          port path   query                  fragment (never sent)
```

### Methods
| Method | Does | Safe | Idempotent | Typical success code |
|--------|------|------|------------|----------------------|
| GET | read | yes | yes | 200 |
| POST | create | no | **no** | 201 |
| PUT | replace all | no | yes | 200 |
| PATCH | change part | no | not promised | 200 |
| DELETE | remove | no | yes | 204 |

### Status codes
| Code | Meaning | Code | Meaning |
|------|---------|------|---------|
| 200 | OK | 401 | Who are you? (not logged in) |
| 201 | Created | 403 | Known, but not allowed |
| 204 | Done, no body | 404 | Not found |
| 301 | Moved permanently | 405 | Method not allowed |
| 304 | Use your cached copy | 415 | Can't read that body format |
| 400 | Bad request | 429 | Too many requests |
| 500 | Server bug | 503 | Server down / busy |

### requests
```python
import requests

r = requests.get(url, params={"category": "tea"})       # query string
r = requests.post(url, json={"quantity": 2})            # JSON body (sets Content-Type)
r = requests.post(url, data={"quantity": 2})            # form body
r = requests.get(url, headers={"Authorization": "Bearer TOKEN"})
r = requests.get(url, allow_redirects=False, timeout=5)

r.status_code, r.reason, r.ok        # 200, "OK", True
r.headers["Content-Type"]            # case-insensitive
r.text, r.content, r.json()          # str, bytes, Python data
r.raise_for_status()                 # exception for 4xx / 5xx
r.history                            # redirects followed

s = requests.Session()               # keeps cookies, like a browser
s.post(login_url, json={"name": "Priya"})
s.get(me_url)                        # cookie sent automatically
```

## Practice

1. Each lesson ends with **PRACTICE ASSIGNMENTS**. Write your answers in
   `learning/06_http/my_solutions/` (create the folder). To use the chai shop from
   there, start each file with:
   ```python
   import sys
   from pathlib import Path
   sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # find shop_server.py
   from shop_server import start_in_background
   BASE_URL = start_in_background()
   ```
2. To try the methods yourself on a server running on your laptop, follow
   [how_to_test_http_methods_locally.md](how_to_test_http_methods_locally.md): two
   terminals, step by step, with the output you should see.
3. After lesson 6, solve [practice_problems.py](practice_problems.py). It checks
   itself, like the Python, OOPS and DSA practice files:
   ```
   mkdir learning/06_http/my_solutions
   copy learning/06_http/practice_problems.py learning/06_http/my_solutions/
   python learning/06_http/my_solutions/practice_problems.py
   ```

| # | Problem | Practises | Level |
|---|---------|-----------|-------|
| 1 | Menu board | GET, `.json()` | Easy |
| 2 | Price check | status codes (404) | Easy |
| 3 | Budget pick | query parameters | Easy |
| 4 | Health check | status families, no redirects | Medium |
| 5 | Order by name | GET then POST | Medium |
| 6 | Make it 3 cups | PATCH | Medium |
| 7 | Cancel button | DELETE, 204 vs 404 | Medium |
| 8 | Stay logged in | cookies, `Session` | Medium |
| 9 | Day's income | Authorization header, 401/403 | Hard |
| 10 | Follow the signboards | redirects by hand, `Location` | Hard |

Then type `/review-practice` in Claude Code to get your solution reviewed.

## Final projects

1. **Chai shop app (command line)** - a menu-driven program like
   `eCommerceDBconnection/main.py`: 1) show menu 2) place order 3) view my order
   4) change quantity 5) cancel order 6) exit. It must handle every status code with
   a friendly message and never crash when the shop is closed (`ConnectionError`).
2. **Website health monitor** - read a list of URLs from a text file, check each one
   every minute, and print a table: status code, response time in ms, days until the
   certificate expires. Mark anything that is not 2xx in a `PROBLEMS` section.
3. **Bridge to topic 7** - read `shop_server.py` from top to bottom and write, in
   your own words, what each handler does. Then add one new endpoint to a copy in
   `my_solutions/`: `GET /orders?customer=Priya` that lists one customer's orders.
   You have just written your first API.
