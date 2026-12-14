r"""
LESSON 5: HEADERS AND BODY - THE ENVELOPE AND THE LETTER
========================================================

REAL LIFE IDEA
--------------
A courier packet has two parts:

    ENVELOPE (outside)                        LETTER (inside)
    ------------------                        ---------------
    To / From address, "FRAGILE",             The actual content you
    "Documents only", weight, stamp           want to deliver
            |                                         |
         HEADERS                                    BODY

The post office reads ONLY the envelope to decide what to do. In the same
way, the server (and every proxy in between) reads the HEADERS to know who
you are, what format you are sending, and what you want back. The BODY is
the data itself: a JSON order, an HTML page, an image.

    HEADERS are "Name: value" lines. Names are case-insensitive:
    "Content-Type" and "content-type" are the same header.

HEADERS YOU WILL SEE ALL THE TIME
---------------------------------
    In the REQUEST (client -> server)
        Host            which website        127.0.0.1:8765
        User-Agent      who is asking        python-requests/2.x, Chrome/...
        Accept          what I can read      application/json
        Content-Type    what my body is      application/json
        Content-Length  body size in bytes   48
        Authorization   my ID / token        Bearer chai-staff-123
        Cookie          my session slip      session=abc123   (lesson 6)

    In the RESPONSE (server -> client)
        Content-Type    what the body is     text/html, application/json
        Content-Length  body size in bytes   74
        Location        where to go / where the new thing is   /orders/1
        Set-Cookie      "keep this slip"     session=abc123   (lesson 6)
        Server, Date    who answered, when

    Common Content-Types
        application/json                    {"customer": "Priya"}
        application/x-www-form-urlencoded   customer=Priya&quantity=2  (HTML forms)
        text/html, text/css, text/plain     web pages and text
        multipart/form-data                 file uploads
        image/png, application/pdf          files

SYNTAX (requests)
-----------------
    requests.get(url, headers={"Name": "value"})   # send extra headers
    requests.post(url, json=data)    # body as JSON; sets Content-Type for you
    requests.post(url, data=data)    # body as a form; different Content-Type!
    response.headers["Content-Type"] # read a response header
    response.text                    # body as a string
    response.content                 # body as raw bytes (images, PDFs)
    response.json()                  # body parsed from JSON into Python

HOW TO RUN
----------
    python learning/06_http/05_headers_and_body.py
"""

import requests

from shop_server import STAFF_TOKEN, start_in_background

BASE_URL = start_in_background()


# ---------------------------------------------------------------
# Example 1: What does requests send by default?
# ---------------------------------------------------------------
# /echo replies with exactly what it received - a mirror.
print("--- Example 1: default request headers ---")

echo = requests.get(BASE_URL + "/echo").json()
for name, value in echo["headers"].items():
    print(f"  {name}: {value}")
#   Host: 127.0.0.1:8765
#   User-Agent: python-requests/2.x
#   Accept-Encoding: gzip, deflate
#   Accept: */*
#   Connection: keep-alive


# ---------------------------------------------------------------
# Example 2: Send your own headers
# ---------------------------------------------------------------
print("\n--- Example 2: custom headers ---")

my_headers = {
    "User-Agent": "ChaiLearner/1.0",     # introduce yourself
    "Accept": "application/json",        # "please answer in JSON"
    "Accept-Language": "ta-IN",          # "I prefer Tamil" (servers may ignore it)
}
echo = requests.get(BASE_URL + "/echo", headers=my_headers).json()
print("  User-Agent the server saw     :", echo["headers"]["User-Agent"])
print("  Accept-Language the server saw:", echo["headers"]["Accept-Language"])


# ---------------------------------------------------------------
# Example 3: Read response headers
# ---------------------------------------------------------------
print("\n--- Example 3: response headers ---")

for path in ("/", "/style.css", "/menu"):
    response = requests.get(BASE_URL + path)
    print(f"  {path:<10} Content-Type: {response.headers['Content-Type']:<26}"
          f" Content-Length: {response.headers['Content-Length']}")
#   /          Content-Type: text/html; charset=utf-8   Content-Length: 485
#   /style.css Content-Type: text/css                   Content-Length: 62
#   /menu      Content-Type: application/json           Content-Length: 448

response = requests.get(BASE_URL + "/menu")
print("  Lower-case works too:", response.headers["content-type"])   # case-insensitive
print("  Server:", response.headers["Server"])                       # ChaiShop/1.0


# ---------------------------------------------------------------
# Example 4: json= vs data= - the Content-Type decides how the body is read
# ---------------------------------------------------------------
print("\n--- Example 4: the same order, two body formats ---")
order = {"customer": "Priya", "item_id": 1, "quantity": 2}

as_json = requests.post(BASE_URL + "/echo", json=order).json()
as_form = requests.post(BASE_URL + "/echo", data=order).json()
print("  json= Content-Type:", as_json["headers"]["Content-Type"])  # application/json
print("        body        :", as_json["body"])     # {"customer": "Priya", "item_id": 1, "quantity": 2}
print("  data= Content-Type:", as_form["headers"]["Content-Type"])  # application/x-www-form-urlencoded
print("        body        :", as_form["body"])     # customer=Priya&item_id=1&quantity=2

# Our shop only reads JSON, so the form version is refused:
print("  POST /orders with data=:", requests.post(BASE_URL + "/orders", data=order).status_code)  # 415
print("  POST /orders with json=:", requests.post(BASE_URL + "/orders", json=order).status_code)  # 201


# ---------------------------------------------------------------
# Example 5: Authorization header - the staff ID card
# ---------------------------------------------------------------
print("\n--- Example 5: Authorization ---")

staff = {"Authorization": f"Bearer {STAFF_TOKEN}"}    # "Bearer" = "whoever holds this token"
response = requests.get(BASE_URL + "/kitchen", headers=staff)
print("  Kitchen status:", response.status_code)       # 200
for o in response.json():
    print(f"  Order {o['id']}: {o['quantity']} x {o['item_name']} for {o['customer']}")


# ---------------------------------------------------------------
# Example 6: text, content and json() - three views of one body
# ---------------------------------------------------------------
print("\n--- Example 6: reading the body ---")

response = requests.get(BASE_URL + "/menu/1")
print("  .text    ->", type(response.text).__name__, repr(response.text[:20]))      # str
print("  .content ->", type(response.content).__name__, repr(response.content[:20]))  # bytes
print("  .json()  ->", type(response.json()).__name__, response.json()["name"])   # dict Masala Chai

page = requests.get(BASE_URL + "/")
print("  The home page is HTML, so use .text:", page.text.splitlines()[0])        # <!DOCTYPE html>


# ---------------------------------------------------------------
# COMMON MISTAKES
# ---------------------------------------------------------------
print("\n--- Common mistakes ---")

# 1. Calling .json() on a body that is not JSON (an HTML page).
try:
    requests.get(BASE_URL + "/").json()
except requests.exceptions.JSONDecodeError:
    print("  .json() on HTML -> JSONDecodeError. Check Content-Type first.")

# 2. Sending JSON as text without the header:
#        requests.post(url, data='{"quantity": 2}')
#    The body looks like JSON, but no "Content-Type: application/json" is
#    sent, so the server refuses or misreads it. Use json= instead.
#
# 3. Putting secrets in your code, like STAFF_TOKEN here. Fine for a toy
#    shop, never for a real app: read tokens from environment variables.


# ===============================================================
# PRACTICE ASSIGNMENTS  (write answers in learning/06_http/my_solutions/)
# ===============================================================
# 1. (Easy) Call /echo with a header "X-Table-Number: 7" and print the
#    value the server received.
#
# 2. (Easy) Print EVERY response header of GET /menu/2, one per line.
#
# 3. (Medium) Send a DELETE to /echo with a JSON body {"reason": "late"}.
#    Print the method, the Content-Type and the body the server saw.
#
# 4. (Medium) Write fetch_any(path) that prints the body nicely based on
#    the Content-Type: a JSON body as items, an HTML body as just its first
#    line, a CSS body as plain text. Try "/", "/style.css" and "/menu".
#
# 5. (Hard) Write kitchen_report(token) that returns a dict
#    {"orders": N, "cups_of_tea": T, "income": Rs} from /kitchen. If the
#    token is wrong, it should raise PermissionError with the server's
#    message. Place 3 orders first so the report has data.
#
# 6. THINK AND WRITE (no code): open any website, press F12 -> Network,
#    click the first request. Write down 3 request headers and 3 response
#    headers you saw and what you think each one means.
