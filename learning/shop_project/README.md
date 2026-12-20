# Learning Shop - your separate thread project

> One online shop that grows with every topic, kept **fully separate** from your
> earlier work. It has its own folder, `learning/shop_project/`, and its own MySQL
> database, `learning_shop`.

## Why a separate project

Your earlier e-commerce work stays exactly as it is, so nothing overlaps:

| | Your earlier work (never changed) | Learning Shop (new) |
|---|---|---|
| Folder | `OOPS/ecommerce/`, `eCommerceDBconnection/` | `learning/shop_project/` |
| Database | `sampleEcomDB` | `learning_shop` |
| Tables | `products` | `products`, `customers`, `orders`, `order_items` |
| Connection | `eCommerceDBconnection/db_connection.py` (reads `DB_NAME`) | [db.py](db.py) (database name fixed, never reads `DB_NAME`) |

Your other databases (`ktkcompany`, `sharucollege`) and the MySQL practice database
(`food_delivery_practice`) are separate too. Read your earlier code as an example
whenever you like; build the new code here.

## The tables

```
customers 1---* orders 1---* order_items *---1 products
```

| Table | Columns | Sample rows |
|-------|---------|-------------|
| `products` | product_id, product_name (unique), category, price, stock, created_at | 6 (one out of stock) |
| `customers` | customer_id, full_name, email (unique), phone, city, created_at | 3 (Meena has no orders) |
| `orders` | order_id, customer_id, status (placed/shipped/delivered/cancelled), ordered_at | 4 |
| `order_items` | order_id, product_id, quantity, unit_price (price at order time) | 6 |

## Setup (once)

1. Open MySQL Workbench -> File -> Open SQL Script -> [schema.sql](schema.sql) -> click
   the lightning icon. It creates `learning_shop` with the 4 tables and sample data.
   Running it again is safe: it only adds what is missing.
2. In PowerShell, from the repo root:
   ```
   pip install mysql-connector-python
   $env:DB_PASSWORD = "your_password"      # skip if your MySQL password is empty
   python learning/shop_project/db.py
   ```
3. You should see every table with its row count, then `Setup OK.`

## Build it topic by topic

You write these files. Claude gives hints and reviews (`/review-practice`), and doesn't
write them for you.

| When | What you add | Your file(s) |
|------|--------------|--------------|
| Week of 14 Dec | Stock, customers, orders, cancellations and a sales report: 10 self-checking problems | [practice_week1.py](practice_week1.py) -> `my_solutions/` |
| Then | Group your week 1 functions into `CustomerCRUD` and `OrderCRUD` classes, like your `ProductCRUD` | `customers_crud.py`, `orders_crud.py` |
| Now - revise OOPS | `Product`, `Customer`, `Order` classes that load from and save to the tables | `models.py` |
| Now - revise Git | One branch per feature, a pull request to `main`, merge after reading the diff | - |
| 6 HTTP | Compare `06_http/shop_server.py` (data kept in Python dicts, lost on restart) with these tables (kept forever) | `notes.md` |
| 7 REST API | Flask API: `GET/POST/PATCH/DELETE /products`, `POST /orders` with a token | `api.py` |
| 8 Linux | Run the API in WSL; `backup.sh` that copies this folder and runs `mysqldump learning_shop` | `backup.sh` |
| 9 Testing | pytest tests for models, CRUD and API, using a separate test database `learning_shop_test` | `tests/` |
| 10 Customer Discovery | Interview 5 shop owners, then turn what you learn into the next features | `discovery.md` |

## Rules for this project

- Only the databases `learning_shop` and `learning_shop_test`. Every SQL file starts with
  `USE learning_shop;` (or creates it), so it can never run inside another database.
- Connect through `db.py`. Don't copy the connection code into each file.
- Passwords come from environment variables; SQL values use `%s` parameters.
- Commit after every working step.
