r"""
LESSON 1: WHAT IS HTTP?
=======================

REAL LIFE IDEA
--------------
You walk up to a chai shop counter.

    You say "One masala chai, please"     ->  REQUEST
    The shop makes it                     ->  SERVER does the work
    You get chai and a bill of Rs 20      ->  RESPONSE

You always speak first. The shop never runs after you with chai you did
not ask for. That is the whole idea of HTTP:

    CLIENT  ---- request ---->  SERVER
    CLIENT  <--- response ----  SERVER

    Chai shop                       The web
    ---------                       -------
    You, the customer               CLIENT  (browser, mobile app, Python program)
    The shop                        SERVER  (a program running on some computer)
    The shop's address              URL     (http://127.0.0.1:8765/menu)
    "One chai, please"              REQUEST
    The chai + the bill             RESPONSE
    The language you both speak     HTTP = HyperText Transfer Protocol

A protocol is just a set of agreed rules - like "say what you want, then
wait for the shopkeeper to answer".

SYNTAX - an HTTP message is plain TEXT
--------------------------------------
A REQUEST:

    GET /menu HTTP/1.1                 <- request line:  METHOD  PATH  VERSION
    Host: 127.0.0.1:8765               <- headers: extra info, "Name: value"
    Accept: application/json
                                       <- one EMPTY line = "headers finished"
    (body)                             <- data you send (empty for GET)

A RESPONSE:

    HTTP/1.1 200 OK                    <- status line:  VERSION  STATUS-CODE  REASON
    Content-Type: application/json     <- headers
    Content-Length: 52
                                       <- one EMPTY line
    [{"id": 1, "name": "Masala Chai"}] <- body: the data you asked for

Every line ends with "\r\n" (carriage return + new line - from old typewriters).

HOW TO RUN
----------
    python learning/06_http/01_what_is_http.py

This lesson opens a small pretend chai shop on your own computer
(shop_server.py), so it works without the internet.
"""

import http.client
import socket

import requests  # if missing:  pip install requests

from shop_server import HOST, PORT, start_in_background

BASE_URL = start_in_background()
print("The chai shop is open at", BASE_URL)


# ---------------------------------------------------------------
# Example 1: HTTP is only text - send it by hand with a socket
# ---------------------------------------------------------------
# A socket is a phone line between two programs. We "dial" the shop,
# say our request as text, and listen until the shop hangs up.
print("\n--- Example 1: a request typed by hand ---")

request_text = (
    "GET /menu/1 HTTP/1.1\r\n"          # request line
    f"Host: {HOST}:{PORT}\r\n"          # header: which shop
    "Connection: close\r\n"             # header: hang up after answering
    "\r\n"                              # empty line: "I am done talking"
)
print("WE SEND:")
print(request_text)

with socket.create_connection((HOST, PORT)) as phone_line:
    phone_line.sendall(request_text.encode("ascii"))   # text -> bytes
    response_bytes = b""
    while True:
        chunk = phone_line.recv(1024)                  # listen, 1024 bytes at a time
        if not chunk:                                  # empty = the shop hung up
            break
        response_bytes += chunk

print("WE GET BACK:")
print(response_bytes.decode("utf-8"))
# HTTP/1.1 200 OK
# Server: ChaiShop/1.0
# Date: ...
# Content-Type: application/json
# Content-Length: 74
#
# {
#   "id": 1,
#   "name": "Masala Chai",
#   ...


# ---------------------------------------------------------------
# Example 2: http.client - Python writes the text for you
# ---------------------------------------------------------------
print("\n--- Example 2: http.client ---")

connection = http.client.HTTPConnection(HOST, PORT)
connection.request("GET", "/menu/2")         # METHOD, PATH
response = connection.getresponse()

print("Status code :", response.status)                  # 200
print("Reason      :", response.reason)                  # OK
print("Content-Type:", response.getheader("Content-Type"))  # application/json
print("Body        :", response.read().decode("utf-8").replace("\n", " "))
connection.close()


# ---------------------------------------------------------------
# Example 3: requests - the easy way most programmers use
# ---------------------------------------------------------------
print("\n--- Example 3: requests ---")

response = requests.get(BASE_URL + "/menu")   # one line = one request + response

print("Status code:", response.status_code)               # 200
print("Content-Type:", response.headers["Content-Type"])  # application/json
menu = response.json()          # JSON text -> Python list of dicts
print("Items on the menu:", len(menu))                    # 5
for item in menu:
    print(f"  {item['id']}. {item['name']:<15} Rs {item['price']}")
#   1. Masala Chai     Rs 20
#   2. Filter Coffee   Rs 25
#   3. Samosa          Rs 15
#   4. Bun Butter Jam  Rs 30
#   5. Ginger Tea      Rs 22


# ---------------------------------------------------------------
# Example 4: your browser is just another client
# ---------------------------------------------------------------
# Try it:
#   1. In one terminal:   python learning/06_http/shop_server.py
#   2. Open Chrome/Edge:  http://127.0.0.1:8765/
#   3. Press F12 -> "Network" tab -> refresh the page.
#      Click a row: you see the same Request and Response parts as above.
#      Notice ONE page made TWO requests: "/" (the HTML) and "/style.css".


# ---------------------------------------------------------------
# COMMON MISTAKES
# ---------------------------------------------------------------
print("\n--- Common mistake: talking to a shop that is closed ---")
# 1. Nobody is listening at that address/port (server not started, wrong
#    port). You get a ConnectionError - the phone just rings and fails.
try:
    requests.get("http://127.0.0.1:8799/menu", timeout=3)   # nothing runs on 8799
except requests.exceptions.ConnectionError:
    print("ConnectionError: no server at port 8799. Is the server running?")

# 2. Typing a request by hand and forgetting the final empty line "\r\n".
#    The server keeps waiting for more headers and your program hangs.
#
# 3. Thinking the server can send you data without being asked. In HTTP
#    the client always asks first. (Live chat apps use extra tricks such
#    as WebSockets for that.)


# ===============================================================
# PRACTICE ASSIGNMENTS  (write answers in learning/06_http/my_solutions/)
# ===============================================================
# 1. (Easy) Change Example 1 to ask for /menu/3. Which item is it, and what
#    is the Content-Length of the response?
#
# 2. (Easy) Using requests (Example 3), print only the items that cost
#    less than Rs 25.
#
# 3. (Medium) Using a socket (Example 1), request "/" and print ONLY the
#    first line of the response (the status line).
#
# 4. (Medium) Using http.client (Example 2), ask for /menu/99. What status
#    code and reason do you get? (You will learn why in lesson 4.)
#
# 5. (Hard) Write a function fetch(path) that uses a socket and returns a
#    tuple (status_code, body_text). Hint: the status code is the second
#    word of the first line, and the body starts after the first "\r\n\r\n".
#
# 6. THINK AND WRITE (no code): pick 3 apps on your phone (for example
#    Swiggy, IRCTC, WhatsApp). For each, who is the client, who is the
#    server, and write one request it sends in plain English
#    (for example: "give me restaurants near my location").
