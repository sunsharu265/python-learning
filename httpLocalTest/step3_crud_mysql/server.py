"""
STEP 3 - CRUD WITH MYSQL (your existing sampleEcomDB.products table)

Goal: the same API as step 2, but the data is saved in MySQL, so it is still
there after a restart. Only one thing changed from step 2: the five CRUD
functions now come from productCRUD.py and talk to MySQL.

CAREFUL: this is your real table. POST, PUT and DELETE change real rows.

Run (from the repo root, in PowerShell):
    $env:DB_PASSWORD = "your-mysql-password"
    python httpLocalTest/step3_crud_mysql/server.py

Postman: exactly the same requests as step 2 (Body -> raw -> JSON):
    GET    http://127.0.0.1:8300/products
    GET    http://127.0.0.1:8300/products/1
    POST   http://127.0.0.1:8300/products
           {"product_name": "Pencil", "category": "Stationery", "price": 5, "stock": 200}
    PUT    http://127.0.0.1:8300/products/<id>
           {"product_name": "Pencil", "category": "Stationery", "price": 6, "stock": 150}
    DELETE http://127.0.0.1:8300/products/<id>

Stop: Ctrl+C in the terminal.
"""

import json
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

import mysql.connector

from productCRUD import ProductCRUD

HOST = "127.0.0.1"
PORT = 8300

crud = ProductCRUD()        # NEW in step 3: the CRUD functions live here now


# ------------------------------------------------------------------
# Validation: same as step 2.
# ------------------------------------------------------------------
def validate(data):
    """Return an error message, or None if the data is fine."""
    if not isinstance(data, dict):
        return "Send a JSON object in the body"

    name = data.get("product_name")
    if not isinstance(name, str) or not name.strip():
        return "product_name is required and must be text"

    category = data.get("category")
    if not isinstance(category, str) or not category.strip():
        return "category is required and must be text"

    price = data.get("price")
    if isinstance(price, bool) or not isinstance(price, (int, float)) or price < 0:
        return "price is required and must be a number, 0 or more"

    stock = data.get("stock")
    if isinstance(stock, bool) or not isinstance(stock, int) or stock < 0:
        return "stock is required and must be a whole number, 0 or more"

    return None


# ------------------------------------------------------------------
# The server: same as step 2, with crud.xxx() instead of xxx().
# ------------------------------------------------------------------
def get_id(path):
    """'/products/3' -> 3.   Anything else -> None."""
    parts = path.strip("/").split("/")
    if len(parts) == 2 and parts[0] == "products" and parts[1].isdigit():
        return int(parts[1])
    return None


class Handler(BaseHTTPRequestHandler):

    def do_GET(self):                           # READ
        if self.path == "/products":
            self.send_json(200, crud.read_all())
            return
        product_id = get_id(self.path)
        product = crud.read_one(product_id) if product_id is not None else None
        if product is None:
            self.send_json(404, {"error": f"Not found: {self.path}"})
        else:
            self.send_json(200, product)

    def do_POST(self):                          # CREATE
        data = self.read_json()
        if self.path != "/products":
            self.send_json(404, {"error": f"Not found: {self.path}"})
            return
        error = validate(data)
        if error:
            self.send_json(400, {"error": error})
            return
        self.send_json(201, crud.create(data))

    def do_PUT(self):                           # UPDATE
        data = self.read_json()
        product_id = get_id(self.path)
        if product_id is None or crud.read_one(product_id) is None:
            self.send_json(404, {"error": f"Not found: {self.path}"})
            return
        error = validate(data)
        if error:
            self.send_json(400, {"error": error})
            return
        self.send_json(200, crud.update(product_id, data))

    def do_DELETE(self):                        # DELETE
        product_id = get_id(self.path)
        product = crud.delete(product_id) if product_id is not None else None
        if product is None:
            self.send_json(404, {"error": f"Not found: {self.path}"})
        else:
            self.send_json(200, {"deleted": product})

    def read_json(self):
        length = int(self.headers.get("Content-Length") or 0)
        try:
            return json.loads(self.rfile.read(length))
        except json.JSONDecodeError:
            return None

    def send_json(self, status, data):
        body = json.dumps(data, indent=2).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


class Server(HTTPServer):
    allow_reuse_address = sys.platform != "win32"   # Windows: error if the port is busy


if __name__ == "__main__":
    # NEW in step 3: check MySQL once before opening the server.
    try:
        count = len(crud.read_all())
    except mysql.connector.Error as error:
        print("Could not read the products table:", error)
        print("Check: 1) MySQL80 is running  2) $env:DB_PASSWORD is set in this terminal")
        sys.exit(1)

    server = Server((HOST, PORT), Handler)
    print(f"Connected to MySQL: {count} products found.")
    print(f"Server running on http://{HOST}:{PORT}   (Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
