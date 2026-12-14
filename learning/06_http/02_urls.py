r"""
LESSON 2: URLs - THE ADDRESS OF EVERYTHING ON THE WEB
=====================================================

REAL LIFE IDEA
--------------
To send a courier you write a full address. A URL (Uniform Resource
Locator) is the same thing for the web.

    https://www.swiggy.com:443/search?query=biryani&veg=true#results
    \___/   \____________/ \_/ \_____/ \_____________________/ \_____/
    scheme       host      port  path          query           fragment

    Part       Courier address                       Example
    ----       ---------------                       -------
    scheme     how to deliver (normal / speed post)  http, https
    host       which building                        www.swiggy.com, 127.0.0.1
    port       which door of that building           443, 8765
    path       which room inside                     /search, /menu/2
    query      a note on the parcel: "veg only"      ?query=biryani&veg=true
    fragment   which page to open AFTER delivery     #results  (never sent to
               - the courier never reads it                     the server!)

SYNTAX
------
    scheme://host:port/path?key1=value1&key2=value2#fragment

    - The port is optional. Default: http -> 80, https -> 443.
    - The query starts with ONE "?"; extra pairs are joined with "&".
    - Spaces and symbols like & # ? must be "percent-encoded":
          space -> %20 (or + in a query)     & -> %26     # -> %23

    PATH vs QUERY - a simple rule:
      path  = WHICH thing you want         /menu/2   (item number 2)
      query = HOW you want it (options)    /menu?category=tea&max_price=20

HOW TO RUN
----------
    python learning/06_http/02_urls.py
"""

from urllib.parse import parse_qs, quote, urlencode, urljoin, urlparse

import requests

from shop_server import start_in_background

BASE_URL = start_in_background()


# ---------------------------------------------------------------
# Example 1: Split a URL into its parts
# ---------------------------------------------------------------
print("--- Example 1: urlparse ---")

url = "https://www.swiggy.com:443/search?query=biryani&veg=true#results"
parts = urlparse(url)

print("scheme  :", parts.scheme)      # https
print("host    :", parts.hostname)    # www.swiggy.com
print("port    :", parts.port)        # 443
print("path    :", parts.path)        # /search
print("query   :", parts.query)       # query=biryani&veg=true
print("fragment:", parts.fragment)    # results


# ---------------------------------------------------------------
# Example 2: Read the query into a dictionary
# ---------------------------------------------------------------
print("\n--- Example 2: parse_qs ---")

# An IRCTC-style search. Note "class" appears twice.
search = "https://example.in/trains?from=MAS&to=SBC&date=2026-12-20&class=SL&class=3A"
query = parse_qs(urlparse(search).query)
print(query)
# {'from': ['MAS'], 'to': ['SBC'], 'date': ['2026-12-20'], 'class': ['SL', '3A']}

# Every value is a LIST, because a key can repeat (class=SL&class=3A).
print("From station:", query["from"][0])     # MAS
print("Classes     :", query["class"])       # ['SL', '3A']


# ---------------------------------------------------------------
# Example 3: Build URLs safely - never glue strings by hand
# ---------------------------------------------------------------
print("\n--- Example 3: urlencode and quote ---")

filters = {"q": "masala chai & samosa", "max_price": 50}
print(urlencode(filters))             # q=masala+chai+%26+samosa&max_price=50

# Without encoding, the "&" inside the text would look like a NEW key.
print(quote("Chennai Central"))       # Chennai%20Central   (for a path)

maps_url = "https://www.google.com/maps/search/?" + urlencode({"api": 1, "query": "chai shop T Nagar"})
print(maps_url)
# https://www.google.com/maps/search/?api=1&query=chai+shop+T+Nagar


# ---------------------------------------------------------------
# Example 4: Path vs query on our chai shop
# ---------------------------------------------------------------
print("\n--- Example 4: path and query with requests ---")

# PATH picks ONE thing: item number 2
item = requests.get(BASE_URL + "/menu/2").json()
print("Item 2:", item["name"])                      # Filter Coffee

# QUERY filters the list. Pass a dict as params= and requests encodes it.
response = requests.get(BASE_URL + "/menu", params={"category": "tea", "max_price": 21})
print("Real URL sent:", response.url)
# http://127.0.0.1:8765/menu?category=tea&max_price=21
for tea in response.json():
    print("  ", tea["name"], "Rs", tea["price"])    # Masala Chai Rs 20


# ---------------------------------------------------------------
# Example 5: The fragment never reaches the server
# ---------------------------------------------------------------
print("\n--- Example 5: the fragment stays with you ---")

# /echo sends back exactly what the server received.
echo = requests.get(BASE_URL + "/echo?table=4#my-notes").json()
print("Server received path:", echo["path"])        # /echo?table=4   (no #my-notes)

# Relative links: a page at /menu/2 that links to "3" or "/orders/1"
print(urljoin(BASE_URL + "/menu/2", "3"))           # http://127.0.0.1:8765/menu/3
print(urljoin(BASE_URL + "/menu/2", "/orders/1"))   # http://127.0.0.1:8765/orders/1


# ---------------------------------------------------------------
# COMMON MISTAKES
# ---------------------------------------------------------------
print("\n--- Common mistakes ---")

# 1. Forgetting the scheme. requests cannot guess http or https.
try:
    requests.get("127.0.0.1:8765/menu")
except requests.exceptions.RequestException as error:
    print("No scheme ->", type(error).__name__)     # InvalidSchema or MissingSchema

# 2. Two "?" in one URL. Only the FIRST "?" starts the query.
wrong = urlparse("https://shop.in/menu?category=tea?max_price=20")
print("Wrong query:", parse_qs(wrong.query))        # {'category': ['tea?max_price=20']}

# 3. Putting a password in the query string:
#       https://bank.in/login?user=priya&password=1234
#    It stays in browser history, server logs and screenshots. Passwords go
#    in the BODY of a POST over HTTPS (lessons 3 and 7).


# ===============================================================
# PRACTICE ASSIGNMENTS  (write answers in learning/06_http/my_solutions/)
# ===============================================================
# 1. (Easy) Split this URL and print each part on its own line:
#    "https://www.irctc.co.in:443/nget/train-search?from=NDLS&to=BCT#top"
#
# 2. (Easy) Use urlencode to build a YouTube search URL for the text
#    "python tutorial for beginners & tips". Print it.
#
# 3. (Medium) Ask the chai shop for all snacks that cost at most Rs 20.
#    Use params=, and print response.url and each item.
#
# 4. (Medium) Write a function describe_url(url) that prints a sentence
#    like: "Go to www.swiggy.com on door 443, room /search, with notes
#    {'query': ['biryani']}". Use the default port when none is given.
#
# 5. (Hard) Write a function build_url(host, path, **options) that returns
#    a full https URL with the options encoded as a query, for example
#    build_url("shop.in", "/menu", category="tea", max_price=20)
#    -> "https://shop.in/menu?category=tea&max_price=20". Skip options
#    whose value is None.
#
# 6. THINK AND WRITE (no code): open 3 websites you use and copy one URL
#    from each. Mark the scheme, host, path, query and fragment. Which
#    parts would change if you searched for something different?
