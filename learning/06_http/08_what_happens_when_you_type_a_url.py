r"""
LESSON 8: WHAT HAPPENS WHEN YOU TYPE A URL AND PRESS ENTER?
===========================================================
(One of the most common interview questions. This lesson ties lessons 1-7
together.)

REAL LIFE IDEA
--------------
You want to call your friend "Arun" and order chai for both of you.

    Step   Phone call                                The web
    ----   ----------                                -------
    1      You know the NAME "Arun"                  You type the URL www.shop.in/menu
    2      Phone looks up Arun's NUMBER in contacts  DNS: name -> IP address (lesson 8)
    3      Ring... "Hello?" "Hello!" "Can you hear   TCP connection: a 3-way handshake
           me?" - now the line is open               (SYN, SYN-ACK, ACK)
    4      Check it is really Arun, switch to a      TLS handshake, only for https
           private line                              (lesson 7)
    5      "Send me the menu"                        HTTP request (lessons 1-5)
    6      Arun reads the menu out                   HTTP response with HTML
    7      The menu says "see the price list         The browser reads the HTML and finds
           and the photos too"                       more files: CSS, JS, images -> MORE requests
    8      You picture the menu in your head         The browser draws (renders) the page

SYNTAX - the Python tool for each step
--------------------------------------
    socket.getaddrinfo(host, port)        # 2. DNS lookup
    socket.create_connection((ip, port))  # 3. TCP connection
    ssl_context.wrap_socket(...)          # 4. TLS  (https only)
    requests.get(url)                     # 2-6 all at once
    html.parser.HTMLParser                # 7. find more files in the HTML

    WORDS
    IP address  = the phone number of a computer, like 127.0.0.1 or 142.250.183.68
    127.0.0.1   = "localhost" = THIS computer (calling your own number)
    port        = which program on that computer answers (8765 = our shop)

HOW TO RUN
----------
    python learning/06_http/08_what_happens_when_you_type_a_url.py
"""

import socket
import time
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse

import requests

from shop_server import start_in_background

BASE_URL = start_in_background()
url = BASE_URL + "/"                  # the "URL you typed"
timeline = []                         # (step name, milliseconds)


def stopwatch(step_name, started):
    milliseconds = (time.perf_counter() - started) * 1000
    timeline.append((step_name, milliseconds))


# ---------------------------------------------------------------
# Step 1: Break the URL into parts (lesson 2)
# ---------------------------------------------------------------
print("--- Step 1: read the URL ---")
parts = urlparse(url)
print("scheme:", parts.scheme, "| host:", parts.hostname, "| port:", parts.port, "| path:", parts.path)
# scheme: http | host: 127.0.0.1 | port: 8765 | path: /


# ---------------------------------------------------------------
# Step 2: DNS - turn a name into an IP address
# ---------------------------------------------------------------
print("\n--- Step 2: DNS lookup ---")
started = time.perf_counter()
print("localhost      ->", socket.gethostbyname("localhost"))   # 127.0.0.1
stopwatch("DNS lookup (localhost)", started)

try:  # needs the internet
    answers = socket.getaddrinfo("www.python.org", 443, proto=socket.IPPROTO_TCP)
    print("www.python.org ->", sorted({answer[4][0] for answer in answers})[:3])
except OSError:
    print("www.python.org -> skipped (no internet)")


# ---------------------------------------------------------------
# Step 3: TCP - open the phone line
# ---------------------------------------------------------------
print("\n--- Step 3: TCP connection ---")
started = time.perf_counter()
line = socket.create_connection((parts.hostname, parts.port), timeout=5)
stopwatch("TCP connect", started)
print("Connected from", line.getsockname(), "to", line.getpeername())
# Connected from ('127.0.0.1', 5xxxx) to ('127.0.0.1', 8765)
# Your side gets a random free port; the shop's side is 8765.


# ---------------------------------------------------------------
# Step 4: TLS - skipped, because this URL is http (see lesson 7)
# ---------------------------------------------------------------
print("\n--- Step 4: TLS ---")
print("Scheme is", parts.scheme, "-> no TLS handshake needed for this local shop.")


# ---------------------------------------------------------------
# Steps 5 and 6: Send the request, read the response
# ---------------------------------------------------------------
print("\n--- Steps 5-6: HTTP request and response ---")
started = time.perf_counter()
line.sendall(
    f"GET {parts.path} HTTP/1.1\r\nHost: {parts.netloc}\r\nConnection: close\r\n\r\n".encode()
)
raw = b""
while chunk := line.recv(4096):
    raw += chunk
line.close()
stopwatch("HTTP request + response", started)

head, _, html = raw.decode("utf-8").partition("\r\n\r\n")
print("Status line:", head.splitlines()[0])       # HTTP/1.1 200 OK
print("Got", len(html), "characters of HTML")


# ---------------------------------------------------------------
# Step 7: The HTML asks for more files -> more requests
# ---------------------------------------------------------------
print("\n--- Step 7: find and fetch the extra files ---")


class ResourceFinder(HTMLParser):
    """Collects files the browser loads automatically (CSS, scripts, images)."""

    def __init__(self):
        super().__init__()
        self.files = []
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "link" and attrs.get("rel") == "stylesheet":
            self.files.append(attrs["href"])
        elif tag in ("script", "img") and "src" in attrs:
            self.files.append(attrs["src"])
        elif tag == "a" and "href" in attrs:
            self.links.append(attrs["href"])     # only fetched if YOU click


finder = ResourceFinder()
finder.feed(html)
print("Loaded automatically:", finder.files)     # ['/style.css']
print("Only if you click   :", finder.links)     # ['/menu', '/menu?category=tea', ...]

started = time.perf_counter()
for file_path in finder.files:
    response = requests.get(urljoin(url, file_path))
    print(f"  GET {file_path} -> {response.status_code} {response.headers['Content-Type']}")
stopwatch("Extra files (CSS)", started)


# ---------------------------------------------------------------
# Step 8: Render - the browser draws the page (we just show the timeline)
# ---------------------------------------------------------------
print("\n--- Timeline ---")
for step_name, milliseconds in timeline:
    print(f"  {step_name:<26} {milliseconds:7.2f} ms")
# On your own computer each step takes about a millisecond. Across the
# internet, DNS + TCP + TLS can take 100+ ms BEFORE the first byte of HTML -
# that is why browsers keep connections open and cache DNS answers.


# ---------------------------------------------------------------
# COMMON MISTAKES
# ---------------------------------------------------------------
# 1. Thinking one page = one request. A news site page can make 100+
#    requests (CSS, JavaScript, fonts, images, ads). Check F12 -> Network.
#
# 2. Mixing up DNS errors and HTTP errors. "Name not resolved" / gaierror
#    means step 2 failed - the server was never even contacted. A 404
#    means steps 2-6 all worked and the server answered "not found".
#
# 3. Saying "the browser sends the URL to the server". It sends the METHOD,
#    PATH and HEADERS. The host name was used for DNS (and sent in the Host
#    header); the #fragment is never sent at all (lesson 2).


# ===============================================================
# PRACTICE ASSIGNMENTS  (write answers in learning/06_http/my_solutions/)
# ===============================================================
# 1. (Easy) Look up the IP addresses of 3 websites you use with
#    socket.getaddrinfo. Do any have more than one address? Why might that be?
#
# 2. (Easy) Try socket.gethostbyname("this-site-does-not-exist-12345.com").
#    Which error do you get, and which step failed?
#
# 3. (Medium) Time the DNS, TCP, TLS and HTTP steps for https://www.python.org
#    yourself (Example 3 of lesson 7 shows the TLS part). Which step is slowest?
#
# 4. (Medium) Add an <img src="/logo.png"> line to HOME_PAGE in
#    shop_server.py (in your my_solutions copy!) and run Step 7 again. What
#    status does /logo.png return, and why does the page still work?
#
# 5. (Hard) Write load_page(url) that fetches a page, finds every CSS, JS
#    and image file in it, fetches them all, and prints a summary table:
#    file, status code, size in bytes, and the total for the page.
#
# 6. THINK AND WRITE (no code): explain, in your own words and in order,
#    everything that happens when you type www.irctc.co.in and press Enter.
#    Practise saying it out loud in under 2 minutes - interview style.
