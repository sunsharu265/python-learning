# 5. MySQL - store and question your data in tables

> Status: Done - revision. Revise with the cheat sheet, then solve the food delivery practice set.

## Why it matters (real life)

Every app you use - Swiggy, IRCTC, your bank - keeps its data in a database. A
database is a set of very strict Excel sheets that many people can read and write at
the same time without losing a single rupee. SQL is the language you use to ask it
questions.

## Subdivisions

| # | Subtopic | Real-life example | Key syntax / commands |
|---|----------|-------------------|-----------------------|
| 1 | Database and table basics | A table is an Excel sheet; a database is the whole workbook | `CREATE DATABASE`, `USE`, `SHOW TABLES` |
| 2 | Data types and constraints | Aadhaar number: one per person (PRIMARY KEY), never blank (NOT NULL) | `INT`, `VARCHAR`, `DECIMAL`, `DATE`, `PRIMARY KEY`, `UNIQUE`, `DEFAULT` |
| 3 | DDL: create, alter, drop | Building, extending, demolishing the shelf itself | `CREATE TABLE`, `ALTER TABLE`, `DROP TABLE` |
| 4 | DML: insert, update, delete | Writing, correcting, striking out entries in the register | `INSERT`, `UPDATE`, `DELETE` |
| 5 | SELECT and filtering | Asking the librarian: "only Tamil books, newest first, show me 5" | `SELECT`, `WHERE`, `ORDER BY`, `LIMIT`, `LIKE`, `BETWEEN`, `IN` |
| 6 | Aggregates and grouping | Class teacher: "average marks per section" | `COUNT`, `SUM`, `AVG`, `MIN`, `MAX`, `GROUP BY`, `HAVING` |
| 7 | Foreign keys and JOINs | Order slip says "customer 7" - look up customer 7 in the customer register | `FOREIGN KEY`, `INNER JOIN`, `LEFT JOIN`, `RIGHT JOIN`, self join |
| 8 | Subqueries | "Students who scored above the class average" - first find the average | `WHERE x > (SELECT ...)`, `IN (SELECT ...)` |
| 9 | Indexes | The index at the back of a textbook - jump to the page, do not read every page | `CREATE INDEX`, `EXPLAIN` |
| 10 | Normalization (1NF-3NF) | Do not write the customer's full address on every order slip; write their ID | splitting tables, keys |
| 11 | Transactions | Bank transfer: money leaves A AND reaches B, or nothing happens | `START TRANSACTION`, `COMMIT`, `ROLLBACK` |
| 12 | Python + MySQL | A shop app that reads and writes the database | `mysql.connector`, `cursor.execute(sql, params)` |

## Syntax cheat sheet

```sql
-- ---------- 1. Database ----------
CREATE DATABASE shop;                       -- make a new database
USE shop;                                   -- work inside it
SHOW TABLES;                                -- list its tables
DESCRIBE products;                          -- columns of one table

-- ---------- 2 + 3. Create a table with constraints ----------
CREATE TABLE customers (
    customer_id INT AUTO_INCREMENT PRIMARY KEY,  -- unique id, MySQL fills it
    full_name   VARCHAR(100) NOT NULL,           -- text, cannot be empty
    email       VARCHAR(100) UNIQUE,             -- no two customers share an email
    city        VARCHAR(50) DEFAULT 'Chennai',   -- used when no city is given
    joined_on   DATE                             -- 'YYYY-MM-DD'
);
CREATE TABLE orders (
    order_id    INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT NOT NULL,
    amount      DECIMAL(10, 2) CHECK (amount > 0),   -- money: never use FLOAT
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)  -- must exist there
);
ALTER TABLE customers ADD COLUMN phone VARCHAR(15);      -- add a column
ALTER TABLE customers MODIFY COLUMN city VARCHAR(80);    -- change its type
ALTER TABLE customers DROP COLUMN phone;                 -- remove a column
DROP TABLE orders;                                       -- delete table + data (careful!)

-- ---------- 4. Insert, update, delete ----------
INSERT INTO customers (full_name, email, city)
VALUES ('Priya Patel', 'priya@mail.com', 'Mumbai'),
       ('Arun Kumar', NULL, 'Chennai');          -- many rows in one statement
UPDATE customers SET city = 'Pune' WHERE customer_id = 1;  -- ALWAYS use WHERE
DELETE FROM customers WHERE customer_id = 2;               -- ALWAYS use WHERE

-- ---------- 5. Select and filter ----------
SELECT full_name, city FROM customers;                  -- some columns
SELECT * FROM customers WHERE city = 'Mumbai';          -- filter rows
SELECT * FROM customers WHERE email IS NULL;            -- NULL needs IS, not =
SELECT * FROM customers WHERE full_name LIKE 'A%';      -- starts with A
SELECT * FROM orders WHERE amount BETWEEN 100 AND 500;  -- inclusive range
SELECT * FROM customers WHERE city IN ('Delhi', 'Pune');-- any of a list
SELECT * FROM orders ORDER BY amount DESC LIMIT 3;      -- top 3 biggest
SELECT DISTINCT city FROM customers;                    -- unique values only

-- ---------- 6. Aggregates and grouping ----------
SELECT COUNT(*) FROM customers;                         -- number of rows
SELECT city, COUNT(*) AS total
FROM customers
GROUP BY city                                           -- one row per city
HAVING COUNT(*) > 2;                                    -- filter AFTER grouping
-- WHERE filters rows before grouping; HAVING filters groups after.

-- ---------- 7. Joins ----------
SELECT o.order_id, c.full_name, o.amount
FROM orders o
INNER JOIN customers c ON c.customer_id = o.customer_id;   -- only matches

SELECT c.full_name, o.order_id
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.customer_id;       -- all customers,
                                                           -- NULL if no orders
-- self join: a table joined to itself (needs a referred_by column
-- that stores another customer's id, as in practice_problems.sql)
SELECT c.full_name, r.full_name AS referred_by
FROM customers c
LEFT JOIN customers r ON r.customer_id = c.referred_by;

-- ---------- 8. Subquery ----------
SELECT * FROM orders
WHERE amount > (SELECT AVG(amount) FROM orders);           -- above average

-- ---------- 9. Index ----------
CREATE INDEX idx_customers_city ON customers(city);        -- faster WHERE city = ...
EXPLAIN SELECT * FROM customers WHERE city = 'Mumbai';     -- is the index used?

-- ---------- 11. Transaction ----------
START TRANSACTION;
UPDATE accounts SET balance = balance - 500 WHERE id = 1;  -- money out of A
UPDATE accounts SET balance = balance + 500 WHERE id = 2;  -- money into B
COMMIT;                                                    -- save both
-- ROLLBACK;                                               -- or cancel both
```

```python
# ---------- 12. Python + MySQL ----------
# pip install mysql-connector-python   (not installed yet in your Python 3.13)
import os
import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password=os.environ.get("DB_PASSWORD", ""),   # never type the password in code
    database="food_delivery_practice",
)
cursor = conn.cursor(dictionary=True)              # rows come back as dicts

city = input("City: ")
cursor.execute(
    "SELECT full_name FROM customers WHERE city = %s",   # %s placeholder
    (city,),                                              # values as a tuple
)                                                         # -> safe from SQL injection
for row in cursor.fetchall():
    print(row["full_name"])

cursor.execute("UPDATE customers SET city = %s WHERE customer_id = %s", ("Pune", 1))
conn.commit()                                      # INSERT/UPDATE/DELETE need commit
cursor.close()
conn.close()
```

### Normalization in one table

| Form | Rule | Real-life check |
|------|------|-----------------|
| 1NF | One value per cell, no repeating columns | Not `items = "dosa, idli, coffee"` in one cell |
| 2NF | Every column depends on the WHOLE key | In `order_items(order_id, item_id)`, `item_name` depends only on `item_id`, so it belongs in `menu_items` |
| 3NF | No column depends on another non-key column | `restaurant_city` in `orders` depends on `restaurant_id`, so keep it only in `restaurants` |

## Practice

Open [practice_problems.sql](practice_problems.sql). It builds a **food delivery app**
database (customers, restaurants, menu, orders, delivery partners) and asks 25
business questions, from easy to hard, plus 3 Python + MySQL tasks.

1. Open MySQL Workbench -> File -> Open SQL Script -> `practice_problems.sql`.
2. Run the whole file once (lightning icon). It creates a separate database called
   `food_delivery_practice`, so your `ktkcompany` and `sharucollege` databases are
   not touched. Run it again any time to reset the data.
3. Write your answers in `learning/05_mysql/my_solutions/answers.sql`.
4. For the Python tasks, install the connector first:
   `pip install mysql-connector-python`, and set your password in PowerShell with
   `$env:DB_PASSWORD = "your_password"`.

## Final projects

These all use the separate Learning Shop database, `learning_shop`
([../shop_project/](../shop_project/README.md)). Your `sampleEcomDB` and
`eCommerceDBconnection/` are never touched.

1. **Shop database** - run `learning/shop_project/schema.sql`, draw its 4 tables on
   paper and check each one against 1NF-3NF. Then add a `reviews` table (a customer
   rates a product 1-5, once per product) to `schema.sql`, with foreign keys.
2. **Order placement in Python** - `learning/shop_project/orders.py`: a customer places
   an order for several products. Use one transaction: if any product is out of
   stock, `ROLLBACK` the whole order and reduce no stock.
3. **Monthly report** - `learning/shop_project/report.py` prints, for a month the user types in,
   total sales, the top 3 products, and the customer who spent the most, using
   `GROUP BY`, `JOIN` and `LIMIT`.
