"""
STEP 4 - ONE REUSABLE SERVER FOR MANY CRUDS

Goal: the server knows nothing about products. It looks up the first part of
the path in RESOURCES and calls that CRUD object's methods. To add orders or
users later, write orderCRUD.py / userCRUD.py and add one line to RESOURCES.

NEW in step 4:
    - validation.py: one shared check, each CRUD only lists its FIELDS
    - 405 when the method does not fit the path (POST /products/1, PATCH ...)
    - 503 instead of a crash when MySQL stops while the server runs

CAREFUL: this is your real sampleEcomDB.products table.

Run (from the repo root, in PowerShell):
    $env:DB_PASSWORD = "your-mysql-password"
    python httpLocalTest/step4_reusable/server.py

Postman: the same requests as step 3, plus GET http://127.0.0.1:8300/ to list resources.
"""

import json
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

import mysql.connector

from productCRUD import ProductCRUD

HOST = "127.0.0.1"
PORT = 8300

# path name -> the CRUD object that handles it. Add one line per new CRUD.
RESOURCES = {
    "products": ProductCRUD(),
    "orders": OrderCRUD(),
    "users": UserCRUD(),
}


def split_path(path):
    """'/products' -> ('products', None)    '/products/3' -> ('products', 3)
    anything else  -> (None, None)"""
    parts = path.strip("/").split("/")
    if len(parts) == 1:
        return parts[0], None
    if len(parts) == 2 and parts[1].isdigit():
        return parts[0], int(parts[1])
    return None, None


def run_crud(method, name, crud, item_id, body):
    """Call the right CRUD method. Returns (status code, data to send)."""
    if item_id is None:                                   # /products
        if method == "GET":
            return 200, crud.read_all()
        if method == "POST":
            error = crud.validate(body)
            if error:
                return 400, {"error": error}
            return 201, crud.create(body)
        return 405, {"error": f"{method} is not allowed on /{name}"}

    # /products/<id>
    if method == "GET":
        row = crud.read_one(item_id)
    elif method == "PUT":
        if crud.read_one(item_id) is None:
            row = None
        else:
            error = crud.validate(body)
            if error:
                return 400, {"error": error}
            row = crud.update(item_id, body)
    elif method == "DELETE":
        row = crud.delete(item_id)
    else:
        return 405, {"error": f"{method} is not allowed on /{name}/{item_id}"}

    if row is None:
        return 404, {"error": f"Not found: /{name}/{item_id}"}
    if method == "DELETE":
        return 200, {"deleted": row}
    return 200, row


class Handler(BaseHTTPRequestHandler):

    def do_GET(self):
        self.route("GET")

    def do_POST(self):
        self.route("POST")

    def do_PUT(self):
        self.route("PUT")

    def do_DELETE(self):
        self.route("DELETE")

    def do_PATCH(self):                 # not supported: answers 405 as JSON
        self.route("PATCH")

    def route(self, method):
        body = self.read_json()                           # read the body first, always
        if self.path == "/":
            self.send_json(200, {"resources": [f"/{name}" for name in RESOURCES]})
            return

        name, item_id = split_path(self.path)
        if name not in RESOURCES:
            self.send_json(404, {"error": f"Not found: {self.path}"})
            return

        try:
            status, data = run_crud(method, name, RESOURCES[name], item_id, body)
        except mysql.connector.Error as error:
            self.log_message("database error: %s", error)
            status, data = 503, {"error": "The database is not available. Is MySQL running?"}
        self.send_json(status, data)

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
    try:
        for crud in RESOURCES.values():
            crud.read_all()                         # check every table can be read
    except mysql.connector.Error as error:
        print("Could not reach MySQL:", error)
        print("Check: 1) MySQL80 is running  2) $env:DB_PASSWORD is set in this terminal")
        sys.exit(1)

    server = Server((HOST, PORT), Handler)
    print(f"Server running on http://{HOST}:{PORT}   resources: {', '.join(RESOURCES)}")
    print("Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
