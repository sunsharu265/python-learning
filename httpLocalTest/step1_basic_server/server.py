"""
STEP 1 - A VERY BASIC SERVER (no data, no database)

Goal: start a server and get an answer from it in Postman.

Run (from the repo root):
    python httpLocalTest/step1_basic_server/server.py

Postman:
    GET http://127.0.0.1:8300/                   -> 200  {"message": "Hello! The server is working."}
    GET http://127.0.0.1:8300/about?name=Pencil  -> 200  {"name": "Product API", "product name": "Pencil", "step": 1}
    GET http://127.0.0.1:8300/about?name=Gel Pen -> 200  ... "product name": "Gel Pen" ...
    GET http://127.0.0.1:8300/about              -> 400  {"error": "Add a name to the URL, like /about?name=Pencil"}
    GET http://127.0.0.1:8300/abc                -> 404  {"error": "Not found: /abc"}

Query parameters: everything after "?" in the URL, as key=value pairs joined
by "&". In Postman you can type them in the URL, or fill the Params tab
(Key: name, Value: Pencil) and Postman writes "?name=Pencil" for you.

Stop: Ctrl+C in the terminal.
"""

import json
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

HOST = "127.0.0.1"      # this computer
PORT = 8300             # the "door number" Postman knocks on


class Handler(BaseHTTPRequestHandler):

    # Python calls do_GET for every GET request. self.path is what was asked for,
    # INCLUDING the query string:  "/about?name=Pencil"
    def do_GET(self):
        url = urlparse(self.path)        # split it:  url.path  = "/about"
                                         #            url.query = "name=Pencil"
        params = parse_qs(url.query)     # query -> dict of lists: {"name": ["Pencil"]}

        if url.path == "/":
            self.send_json(200, {"message": "Hello! The server is working."})
        elif url.path == "/about":
            # .get() with a default: no KeyError when ?name= is missing.
            # [0] because every value is a list (a key can be sent twice).
            name = params.get("name", [None])[0] if params.get("name") else None
            if name:
                name = name.strip()
            self.send_json(200, {"name": "Product API", "product name": name, "step": 1})
        else:
            self.send_json(404, {"error": f"Not found: {url.path}"})

    # Send Python data back to Postman as JSON.
    def send_json(self, status, data):
        body = json.dumps(data, indent=4).encode("utf-8")      # dict -> JSON text -> bytes
        self.send_response(status)                              # 200, 404, ...
        self.send_header("Content-Type", "application/json")    # "this is JSON"
        self.send_header("Content-Length", str(len(body)))      # "this many bytes"
        self.end_headers()
        self.wfile.write(body)                                  # the answer itself


class Server(HTTPServer):
    # On Windows, two servers could silently share one port. This makes the
    # second one fail with an error instead, so you notice.
    allow_reuse_address = sys.platform != "win32"


if __name__ == "__main__":
    server = Server((HOST, PORT), Handler)
    print(f"Server running on http://{HOST}:{PORT}   (Ctrl+C to stop)")
    try:
        server.serve_forever()          # wait for requests and answer them, forever
    except KeyboardInterrupt:
        print("\nServer stopped.")
