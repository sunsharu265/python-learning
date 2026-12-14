# 7. REST API - let programs talk to your app

> Status: Upcoming. Starts after HTTP (topic 6). It builds on the local chai shop server in `06_http/shop_server.py`.

## Why it matters (real life)

When the Swiggy app shows you restaurants, it is not reading a database directly. It
asks an **API**: "give me restaurants near this location", and gets back clean JSON
data. A REST API is like a restaurant menu card for programs: a fixed list of things
you can ask for and exactly how to ask.

## Subdivisions

| # | Subtopic | Real-life example | Key syntax / commands |
|---|----------|-------------------|-----------------------|
| 1 | What REST is, resources | A library: books, members and loans are "things" (resources), each with its own shelf | resource = noun: `/books`, `/members` |
| 2 | Endpoint and URL design | Postal address: `/restaurants/4/menu` goes from big to small, like state -> city -> street | `GET /orders/15`, nouns not verbs |
| 3 | JSON | A filled-in form: labelled fields any app can read | `json.dumps()`, `json.loads()`, `response.json()` |
| 4 | CRUD and HTTP methods | Bank passbook: open account, view, update address, close | Create=`POST`, Read=`GET`, Update=`PUT`/`PATCH`, Delete=`DELETE` |
| 5 | Status codes in APIs | Courier tracking: Delivered (200), New booking (201), Address not found (404) | `200`, `201`, `204`, `400`, `401`, `404`, `422`, `500` |
| 6 | Consuming APIs with `requests` | Calling the restaurant to order: you speak their menu's language | `requests.get(url, params=...)`, `requests.post(url, json=...)` |
| 7 | Authentication | Office ID card at the gate: API key = fixed card; token = visitor pass that expires; JWT = pass with your details printed and sealed | `headers={"Authorization": "Bearer <token>"}` |
| 8 | Pagination, filtering, sorting | Flipkart search: 20 items per page, filter by price, sort by rating | `?page=2&limit=20&sort=price&category=tea` |
| 9 | Build an API with Flask | Opening your own tea stall with a menu board | `@app.get("/menu")`, `jsonify()`, `request.get_json()` |
| 10 | Build an API with FastAPI | Same tea stall, but with automatic order slips and checks | `@app.get("/menu")`, Pydantic models, `/docs` |
| 11 | Connect the API to MySQL | The stall's menu board reads from the real stock register | Flask/FastAPI + `mysql.connector` |
| 12 | API documentation (OpenAPI / Swagger) | The printed menu card customers read before ordering | `/docs`, `openapi.json` |
| 13 | Testing APIs with Postman and curl | A mystery shopper checking the shop | `curl -X POST -H "Content-Type: application/json" -d "{...}" url` |

## Syntax cheat sheet (preview)

```python
import requests
BASE = "http://127.0.0.1:8765"     # the chai shop from 06_http/shop_server.py

r = requests.get(f"{BASE}/menu", params={"category": "tea"})  # READ
print(r.status_code, r.json())                     # 200 and the data as a dict/list

r = requests.post(f"{BASE}/orders",                # CREATE
                  json={"customer": "Priya", "item_id": 1, "quantity": 2})
print(r.status_code)                               # 201 = created

requests.patch(f"{BASE}/orders/1", json={"quantity": 3})  # UPDATE part
requests.delete(f"{BASE}/orders/1")                       # DELETE

headers = {"Authorization": "Bearer chai-staff-123"}  # prove who you are
r = requests.get(f"{BASE}/kitchen", headers=headers)
```

```python
# A tiny Flask API (pip install flask)
from flask import Flask, jsonify, request
app = Flask(__name__)
MENU = [{"id": 1, "name": "Masala Chai", "price": 20}]

@app.get("/menu")                       # GET /menu -> list all items
def list_menu():
    return jsonify(MENU)

@app.post("/menu")                      # POST /menu -> add one item
def add_item():
    item = request.get_json()
    MENU.append(item)
    return jsonify(item), 201           # 201 Created
```

### REST URL rules of thumb

| Good | Bad | Why |
|------|-----|-----|
| `GET /orders` | `GET /getAllOrders` | The method already says "get" |
| `POST /orders` | `POST /createOrder` | Use nouns, let the method be the verb |
| `GET /restaurants/4/menu` | `GET /menu?restaurantId=4` (also OK) | Nested path shows ownership |
| `DELETE /orders/15` | `GET /deleteOrder?id=15` | GET must never change data |

## Practice

Lessons are created one subtopic at a time when you reach this topic: type
`/teach-lesson` in Claude Code.

Warm-up questions to think about now (write answers in
`learning/07_rest_api/my_solutions/warmup.md`):

1. Open any app on your phone (food, train, bank). List 5 things it probably asks its
   API for, and guess the method and URL for each (for example `GET /trains?from=MAS&to=SBC`).
2. Why should `GET /orders/15` never delete or change order 15, even if it would be
   "easier" to code?
3. A wrong password and a missing order are both errors. Which status code fits
   each, and why are they different?
4. Look at `eCommerceDBconnection/product_crud.py`. Which of its functions would
   become which API endpoint?

## Final projects

1. **Learning Shop API (thread project)** - `learning/shop_project/api.py`, a Flask or
   FastAPI app over the `learning_shop` database: `GET /products`, `GET /products/<id>`,
   `POST /products`, `PATCH /products/<id>`, `DELETE /products/<id>`, with correct status
   codes for every case. Your `eCommerceDBconnection/` stays as it is.
2. **Orders with auth** - add `POST /orders` that needs a token in the
   `Authorization` header, reduces stock in one transaction, and returns `201` with the
   new order, `401` without a token, `409` when stock is too low.
3. **Weather or currency client** - a command-line app that calls a free public API
   (for example a currency-rate API), handles errors and timeouts, and caches the
   last answer in a JSON file.
