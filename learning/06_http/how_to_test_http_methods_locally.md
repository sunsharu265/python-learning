# How to test HTTP methods on your own computer

Goal: watch **GET, POST, PUT, PATCH and DELETE** work, using Python, against a server
running on your own laptop. No internet needed. Every output below was copied from a
real run.

## The idea in one picture

You open **two terminals**. One runs the shop (the server), the other is you (the client).

```
TERMINAL 1 - the server                      TERMINAL 2 - you, the client
python learning/06_http/shop_server.py       python
                                             >>> requests.post(BASE + "/orders", json=...)
            <------------- request: POST /orders + JSON body --------------
[shop] POST /orders -> 201
            -------------- response: 201 Created + the new order --------->
                                             >>> r.status_code
                                             201
```

- `127.0.0.1` means "this computer" (also called `localhost`).
- `8765` is the port: the door number the shop listens on.
- So `http://127.0.0.1:8765` = "the chai shop, on my own laptop".

## Step 0 - check your tools (once)

In a VS Code terminal (`Terminal -> New Terminal`), from the repo folder:

```
python --version
python -c "import requests; print(requests.__version__)"
```

You should see `Python 3.13...` and a version number like `2.34.2`. If the second
line gives `ModuleNotFoundError`, run `pip install requests`.

## Step 1 - start the server (Terminal 1)

```
python learning/06_http/shop_server.py
```

You should see:

```
The chai shop is open at http://127.0.0.1:8765/   (press Ctrl+C to close)
```

**Leave this terminal running.** Every request you send will print one line here.

## Step 2 - look at it in the browser (GET only)

Open these in Chrome or Edge:

- <http://127.0.0.1:8765/> - the welcome page
- <http://127.0.0.1:8765/menu> - the menu as JSON
- <http://127.0.0.1:8765/menu/1> - one item
- <http://127.0.0.1:8765/menu?category=tea> - only tea

The address bar can only send **GET**. To send POST, PUT, PATCH or DELETE you need a
program, which is the next step. (Press `F12 -> Network` to see each request.)

## Step 3 - start Python in a second terminal (Terminal 2)

Click the `+` in the terminal panel (or the split icon), then:

```
python
```

At the `>>>` prompt:

```python
>>> import requests
>>> BASE = "http://127.0.0.1:8765"
```

## Step 4 - try each method, one at a time

Type each block, look at the answer, then look at Terminal 1.

### GET - read (changes nothing)

```python
>>> r = requests.get(BASE + "/menu/1")
>>> r.status_code
200
>>> r.json()
{'id': 1, 'name': 'Masala Chai', 'price': 20, 'category': 'tea'}
```

### POST - create something new

```python
>>> r = requests.post(BASE + "/orders", json={"customer": "Priya", "item_id": 1, "quantity": 2})
>>> r.status_code
201
>>> r.json()
{'id': 1, 'customer': 'Priya', 'item_id': 1, 'quantity': 2, 'status': 'placed', 'item_name': 'Masala Chai', 'total': 40}
>>> r.headers["Location"]
'/orders/1'
```

`201` means **Created**, and `Location` tells you where the new order lives. If you
already placed orders, your id is bigger: use **your** id in the steps below.

### GET the new order back

```python
>>> requests.get(BASE + "/orders/1").json()["quantity"]
2
```

### PATCH - change one part

```python
>>> r = requests.patch(BASE + "/orders/1", json={"quantity": 3})
>>> r.status_code, r.json()["quantity"], r.json()["total"]
(200, 3, 60)
```

Only the quantity changed. The customer and item stayed the same.

### PUT - replace the whole thing

```python
>>> r = requests.put(BASE + "/orders/1", json={"customer": "Priya", "item_id": 3, "quantity": 4})
>>> r.status_code, r.json()["item_name"], r.json()["total"]
(200, 'Samosa', 60)
>>> requests.put(BASE + "/orders/1", json={"quantity": 4}).json()
{'error': 'Missing field: customer'}
```

PUT needs **all** the fields, because it replaces the whole order. For a small change, use PATCH.

### DELETE - remove it

```python
>>> r = requests.delete(BASE + "/orders/1")
>>> r.status_code, r.text
(204, '')
>>> r = requests.get(BASE + "/orders/1")
>>> r.status_code, r.json()
(404, {'error': 'No order with id 1'})
```

`204` = done, nothing to send back. Then the order is gone (`404`).

### What Terminal 1 printed

```
[shop] GET /menu/1 -> 200
[shop] POST /orders -> 201
[shop] GET /orders/1 -> 200
[shop] PATCH /orders/1 -> 200
[shop] PUT /orders/1 -> 200
[shop] DELETE /orders/1 -> 204
[shop] GET /orders/1 -> 404
```

That is the server's side of the same conversation: method, path, status code.

Type `exit()` to leave the Python prompt.

## Step 5 - save it as a script

Create `learning/06_http/my_solutions/try_methods.py`, with the server still running
in Terminal 1:

```python
import requests

BASE = "http://127.0.0.1:8765"

try:
    r = requests.post(BASE + "/orders", json={"customer": "Arun", "item_id": 3, "quantity": 2})
    order_id = r.json()["id"]
    print("POST  ", r.status_code, r.json()["total"])

    r = requests.get(f"{BASE}/orders/{order_id}")
    print("GET   ", r.status_code, r.json()["quantity"])

    r = requests.patch(f"{BASE}/orders/{order_id}", json={"quantity": 5})
    print("PATCH ", r.status_code, r.json()["total"])

    r = requests.delete(f"{BASE}/orders/{order_id}")
    print("DELETE", r.status_code)
except requests.exceptions.ConnectionError:
    print("Cannot reach the shop. Is Terminal 1 running shop_server.py?")
```

Run it in Terminal 2: `python learning/06_http/my_solutions/try_methods.py`.
It prints `POST 201 30`, `GET 200 2`, `PATCH 200 75`, `DELETE 204`. Now stop the
server (Step 7) and run it again: you get the friendly `Cannot reach the shop` message.

## Step 6 (optional) - the same requests without Python

**Git Bash** (`curl`; `-i` shows the status line and headers):

```
curl -i http://127.0.0.1:8765/menu/2
curl -i -X POST http://127.0.0.1:8765/orders -H "Content-Type: application/json" -d '{"customer": "Arun", "item_id": 3, "quantity": 2}'
curl -X PATCH http://127.0.0.1:8765/orders/2 -H "Content-Type: application/json" -d '{"quantity": 5}'
curl -i -X DELETE http://127.0.0.1:8765/orders/2
```

Use your own order id instead of `2`. The first line of each `-i` answer is the status
line, like `HTTP/1.1 201 Created` or `HTTP/1.1 204 No Content`.

**PowerShell**:

```powershell
$BASE = "http://127.0.0.1:8765"
Invoke-RestMethod "$BASE/menu/4"
$order = Invoke-RestMethod -Method Post -Uri "$BASE/orders" -ContentType "application/json" -Body '{"customer": "Meena", "item_id": 5, "quantity": 2}'
$order | Format-List
Invoke-RestMethod -Method Patch -Uri "$BASE/orders/$($order.id)" -ContentType "application/json" -Body '{"quantity": 4}' | Format-List
(Invoke-WebRequest -Method Delete -Uri "$BASE/orders/$($order.id)" -UseBasicParsing).StatusCode
```

`$order | Format-List` shows `item_name : Ginger Tea` and `total : 44`; after the PATCH
the total is `88`; the DELETE prints `204`.

A point-and-click option: the **Thunder Client** extension for VS Code (or Postman)
lets you pick the method from a dropdown and type the JSON body in a box.

## Step 7 - stop the server

Click into Terminal 1 and press `Ctrl+C`. It prints `Shop closed.`

The shop keeps orders in Python dictionaries, in memory, so **every order is gone after
a restart**. Your Learning Shop keeps them in MySQL tables, so they last. Joining the two
(HTTP in front, MySQL behind) is exactly what topic 7, REST API, builds.

## HTTP methods and your CRUD

| CRUD | SQL | HTTP method | Example URL | Success code | Your ProductCRUD method |
|------|-----|-------------|-------------|--------------|-------------------------|
| Create | `INSERT` | POST | `/products` | 201 | `add_product` |
| Read all | `SELECT` | GET | `/products` | 200 | `view_all_products` / `get_all_products` |
| Read one | `SELECT ... WHERE id` | GET | `/products/5` | 200, or 404 if missing | `view_product_by_id` / `get_product` |
| Search | `SELECT ... LIKE` | GET | `/products?search=mouse` | 200 | `search_products` |
| Change part | `UPDATE` | PATCH | `/products/5` | 200 | `update_product` |
| Replace all | `UPDATE` every column | PUT | `/products/5` | 200 | - |
| Delete | `DELETE` | DELETE | `/products/5` | 204 | `delete_product` |

## When something goes wrong

| You see | Why | Fix |
|---------|-----|-----|
| `ConnectionError` / "No connection could be made" | The server is not running, or the port is wrong | Do Step 1 and check Terminal 1 |
| `OSError ... 10048` when starting the server | Another copy is already running on port 8765 | Close the other terminal, or press `Ctrl+C` there |
| `415` | You sent `data=` instead of `json=` | Use `json={...}` |
| `405` | That URL doesn't support that method (for example `DELETE /menu`) | Read `r.headers["Allow"]` |
| `404` on `/orders/1` | That order doesn't exist (deleted, or the server restarted) | POST a new order and use its id |
| `400` | A field is missing or has a bad value | Read `r.json()["error"]` |
| `Ctrl+C` does nothing | You pressed it in Terminal 2 | Click into Terminal 1 first |

## Check yourself

1. Which of the five methods changed data on the server?
2. Why did DELETE come back with an empty body?
3. Run the POST line twice: how many orders exist? Run the PUT line twice: did anything
   new appear? Which word from lesson 3 describes the difference?
4. In the server terminal, where does the number at the end of each line come from?
5. In this week's practice, which HTTP method would `restock()`, `cancel_order()` and
   `sales_report()` use in a web API, and why?
