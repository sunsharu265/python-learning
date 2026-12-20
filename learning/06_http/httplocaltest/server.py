"""
SAMPLE 1: A SIMPLE SERVER - YOUR FIRST API
==========================================

REAL LIFE IDEA
--------------
Think of a small chai shop counter. A customer walks up and asks for
something. The person at the counter listens, then gives an answer slip.
The customer always asks first; the counter only answers.

    Chai shop counter                Our program
    -----------------                -----------
    The shop                         the SERVER (this file, while it runs)
    The shop's address               HOST = "127.0.0.1"  (means "this computer")
    The counter number               PORT = 8100
    A customer                       the CLIENT (Postman, for us)
    "Show me the menu"               a REQUEST:  method GET,  path /menu
    "Here is my name, greet me"      a REQUEST:  method POST, path /greet + a body
    The answer slip                  the RESPONSE: a status code + JSON data
    "Sorry, we don't have that"      status 404 Not Found

An API is simply the list of requests a server knows how to answer.
Writing those answers is backend work. There is no HTML here: the server
answers in JSON, the text format apps use to send data to each other.

    JSON looks like a Python dict:    {"name": "Masala Chai", "price": 20}
    (but always with double quotes "", and true/false/null instead of
     True/False/None)

SYNTAX
------
    class MyHandler(BaseHTTPRequestHandler):  <- one handler object answers one request
        def do_GET(self):                     <- Python calls this for every GET request
            self.path                         <- what was asked for, e.g. "/menu"
            self.send_response(200)           <- 1. the status code
            self.send_header("Content-Type", "application/json")
                                              <- 2. extra info about the answer
            self.end_headers()                <- 3. "extra info finished"
            self.wfile.write(body_bytes)      <- 4. the answer itself, as bytes

        def do_POST(self):                    <- Python calls this for every POST request
            self.rfile.read(n)                <- read n bytes the client sent (the body)

    server = HTTPServer((HOST, PORT), MyHandler)  <- open the shop at an address
    server.serve_forever()                        <- keep answering until Ctrl+C

HOW TO RUN
----------
1. Start the server from the repo root:

       python learning/06_http/httplocaltest/server.py

   You should see:

       Chai shop API is open at http://127.0.0.1:8100
       Press Ctrl+C to close it.

   Leave this terminal open: the server is now waiting for requests.

2. Open the Postman DESKTOP app. (The Postman website cannot reach your
   own computer unless the Postman Desktop Agent is installed.)
   Click "+" to open a new request tab, then try each request below.

   Request 1:   GET  http://127.0.0.1:8100/
       Click Send. Status: 200 OK. Body:
           {
             "message": "Welcome to the Chai Shop API"
           }

   Request 2:   GET  http://127.0.0.1:8100/menu
       Status: 200 OK. Body:
           [
             {
               "name": "Masala Chai",
               "price": 20
             },
             {
               "name": "Samosa",
               "price": 15
             },
             {
               "name": "Filter Coffee",
               "price": 25
             }
           ]

   Request 3:   GET  http://127.0.0.1:8100/biryani
       Status: 404 Not Found. Body:
           {
             "error": "Nothing at /biryani"
           }

   Request 4:   POST  http://127.0.0.1:8100/greet
       Change GET to POST in the dropdown. Then: Body tab -> raw -> JSON,
       and type:
           {"name": "Priya"}
       Status: 200 OK. Body:
           {
             "message": "Hello Priya, your chai is coming!"
           }

   Request 5:   POST  http://127.0.0.1:8100/greet   with an empty body
       Status: 400 Bad Request. Body:
           {
             "error": "Send JSON like {\"name\": \"Priya\"}"
           }

3. Look back at the server terminal. Every request printed one line:

       127.0.0.1 - - [20/Dec/2026 16:05:12] "GET /menu HTTP/1.1" 200 -
       ^ who asked    ^ when                 ^ what was asked      ^ status code

4. Press Ctrl+C in the server terminal to close the shop.
"""

import json
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

# ---------------------------------------------------------------
# Example 1: the shop's address
# ---------------------------------------------------------------
HOST = "127.0.0.1"      # "this computer" only - nobody else on the Wi-Fi can reach it
PORT = 8100             # the counter number. Any free number from 1024 to 65535 works.

# The data our shop knows about. A real app would read this from a database.
MENU = [
    {"name": "Masala Chai", "price": 20},
    {"name": "Samosa", "price": 15},
    {"name": "Filter Coffee", "price": 25},
]


# ---------------------------------------------------------------
# Example 2: the person at the counter (the handler)
# ---------------------------------------------------------------
# For EVERY request that arrives, Python creates one SimpleHandler object
# and calls do_GET or do_POST on it, depending on the request's method.
class SimpleHandler(BaseHTTPRequestHandler):

    # A helper we use for every answer: turn Python data into a JSON reply.
    def send_json(self, status, data):
        body = json.dumps(data, indent=2).encode("utf-8")   # dict -> JSON text -> bytes
        self.send_response(status)                           # 1. status code, e.g. 200
        self.send_header("Content-Type", "application/json") # 2. "this answer is JSON"
        self.send_header("Content-Length", str(len(body)))   #    "and it is this many bytes"
        self.end_headers()                                   # 3. extra info finished
        self.wfile.write(body)                               # 4. send the answer

    # A helper for POST: read the JSON the client sent in the body.
    # Returns a dict, or None if the body is empty or not valid JSON.
    def read_json_body(self):
        length = int(self.headers.get("Content-Length", 0))  # how many bytes were sent
        raw = self.rfile.read(length)                        # read exactly that many
        try:
            data = json.loads(raw)                           # JSON text -> Python data
        except json.JSONDecodeError:                         # empty or broken JSON
            return None
        if not isinstance(data, dict):                       # we want {...}, not [...] or 5
            return None
        return data

    # ---------------------------------------------------------------
    # Example 3: answering GET requests ("show me something")
    # ---------------------------------------------------------------
    def do_GET(self):
        if self.path == "/":
            self.send_json(200, {"message": "Welcome to the Chai Shop API"})
        elif self.path == "/menu":
            self.send_json(200, MENU)
        else:
            self.send_json(404, {"error": f"Nothing at {self.path}"})

    # ---------------------------------------------------------------
    # Example 4: answering POST requests ("take this data")
    # ---------------------------------------------------------------
    def do_POST(self):
        data = self.read_json_body()        # always read the body first, even if we
                                            # end up refusing the request
        if self.path != "/greet":
            self.send_json(404, {"error": f"Nothing at {self.path}"})
        elif data is None or "name" not in data:
            self.send_json(400, {"error": 'Send JSON like {"name": "Priya"}'})
        else:
            self.send_json(200, {"message": f"Hello {data['name']}, your chai is coming!"})


# ---------------------------------------------------------------
# Example 5: open the shop and keep it open
# ---------------------------------------------------------------
class ShopServer(HTTPServer):
    # On Windows, Python would let two servers share one port without any
    # error, and requests would go to either of them. This line makes the
    # second server fail instead, so you notice.
    allow_reuse_address = sys.platform != "win32"


if __name__ == "__main__":
    try:
        server = ShopServer((HOST, PORT), SimpleHandler)
    except OSError:
        print(f"Port {PORT} is busy. Is this server already running in another terminal?")
        sys.exit(1)

    print(f"Chai shop API is open at http://{HOST}:{PORT}")
    print("Press Ctrl+C to close it.")
    try:
        server.serve_forever()              # wait for requests, answer them, forever
    except KeyboardInterrupt:               # Ctrl+C
        server.server_close()
        print("\nShop closed.")


# ---------------------------------------------------------------
# COMMON MISTAKES
# ---------------------------------------------------------------
# 1. Typing https:// in Postman. Our server speaks plain http.
#    Postman shows an error like "write EPROTO ... wrong version number".
#    Fix: use http://127.0.0.1:8100/
#
# 2. Sending a request when the server is not running (or to the wrong port).
#    Postman shows: "Error: connect ECONNREFUSED 127.0.0.1:8100".
#    Fix: start server.py first, and check the port number in the URL.
#
# 3. Editing this file and expecting Postman to see the change at once.
#    The running server still has the OLD code in memory.
#    Fix: Ctrl+C, then start server.py again after every change.
#
# 4. Writing the JSON body like Python: {'name': 'Priya'} with single quotes,
#    or with a comma after the last item. That is not valid JSON, so you get
#    400 Bad Request. Fix: double quotes only, no comma after the last item.


# ===============================================================
# PRACTICE ASSIGNMENTS
# (copy this file to learning/06_http/my_solutions/ and change the copy)
# ===============================================================
# 1. (Easy) Add GET /about that answers:
#        {"shop": "Priya's Chai Corner", "opens": "7 AM", "closes": "10 PM"}
#    Test it in Postman. Then send GET /About (capital A). What do you get, and why?
#
# 2. (Easy) In Postman, send DELETE http://127.0.0.1:8100/menu.
#    What status code comes back? Look it up: what does that code mean?
#    (Hint: our handler has no do_DELETE.)
#
# 3. (Medium) Add GET /menu/cheap that returns only the items that cost
#    less than Rs 20. Build the list from MENU with a loop or a list
#    comprehension; don't type the answer by hand.
#
# 4. (Medium) Change POST /greet so it also accepts "cups", for example
#    {"name": "Arun", "cups": 3}, and answers:
#        {"message": "Hello Arun, 3 cups of chai are coming!", "bill": 60}
#    (Masala Chai is Rs 20.) If "cups" is missing, assume 1.
#
# 5. (Hard) POST /greet with {"name": ""} (an empty name) or {"name": 5}
#    (a number) is accepted today. Return 400 with a clear error message for
#    both. Test all four cases in Postman: good name, empty name, number,
#    no "name" at all.
#
# 6. THINK AND WRITE (no code): when you open the Swiggy app and see the
#    restaurant list, what is the client, what is the server, what is the
#    method and what might the path be? Why does the server answer in JSON
#    and not in a finished screen?
