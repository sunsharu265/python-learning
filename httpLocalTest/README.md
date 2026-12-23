# httpLocalTest - build a CRUD API step by step (Python + MySQL, test with Postman)

Do the steps in order. Each folder runs on its own, and each step adds one new idea.
All steps use the same address, `http://127.0.0.1:8300`, so stop one step (`Ctrl+C`)
before starting the next.

| Step | Folder | New idea | Files |
|------|--------|----------|-------|
| 1 | [step1_basic_server/](step1_basic_server/server.py) | A server that answers GET with JSON. 200 and 404. | `server.py` |
| 2 | [step2_crud_memory/](step2_crud_memory/server.py) | CRUD (GET, POST, PUT, DELETE) on a Python dict, with validation. 201 and 400. | `server.py` |
| 3 | [step3_crud_mysql/](step3_crud_mysql/server.py) | The same CRUD, saved in MySQL (`sampleEcomDB.products`) | `server.py`, `productCRUD.py`, `database.py` |
| 4 | [step4_reusable/](step4_reusable/server.py) | One server for many CRUDs (products now; orders and users later). 405 and 503. | `server.py`, `productCRUD.py`, `validation.py`, `database.py` |

## Run a step

From the repo root, in PowerShell:

```powershell
python httpLocalTest/step1_basic_server/server.py
```

Steps 3 and 4 need MySQL (the **MySQL80** service running) and your password, set in
the same terminal. It's never typed in the code:

```powershell
$env:DB_PASSWORD = "your-mysql-password"
python httpLocalTest/step3_crud_mysql/server.py
```

> Steps 3 and 4 use your real `sampleEcomDB.products` table. POST, PUT and DELETE
> change real rows.

## Postman requests (steps 2, 3 and 4)

For POST and PUT, open **Body**, choose **raw**, then **JSON**.

| Method | URL | Body | Answer |
|--------|-----|------|--------|
| GET | `http://127.0.0.1:8300/products` | - | 200, all products |
| GET | `http://127.0.0.1:8300/products/1` | - | 200, one product, or 404 |
| POST | `http://127.0.0.1:8300/products` | `{"product_name": "Pencil", "category": "Stationery", "price": 5, "stock": 200}` | 201, the new product with its `product_id` |
| PUT | `http://127.0.0.1:8300/products/<id>` | all 4 fields, as in POST | 200, the updated product, or 404 |
| DELETE | `http://127.0.0.1:8300/products/<id>` | - | 200 `{"deleted": {...}}`, or 404 |

Validation answers 400 with a message such as `price is required and must be a number, 0 or more`.
Try sending a text price (`"price": "five"`), a negative stock, or no body at all.

## Add a new CRUD in step 4 (orders, users, ...)

1. Copy `step4_reusable/productCRUD.py` to `orderCRUD.py` in the same folder.
2. Rename the class to `OrderCRUD`. Change `FIELDS`, `COLUMNS`, the table name and the SQL.
   Keep the 6 method names (`validate`, `read_all`, `read_one`, `create`, `update`, `delete`).
3. In `step4_reusable/server.py`:

   ```python
   from orderCRUD import OrderCRUD

   RESOURCES = {
       "products": ProductCRUD(),
       "orders": OrderCRUD(),
   }
   ```

4. Restart the server. `/orders` and `/orders/<id>` now work, and nothing else in
   `server.py` changes.
