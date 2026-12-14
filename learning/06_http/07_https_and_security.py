r"""
LESSON 7: HTTPS - HTTP INSIDE A SEALED ENVELOPE
===============================================

REAL LIFE IDEA
--------------
    HTTP  = a POSTCARD. Every person who handles it (the Wi-Fi owner, the
            internet provider, anyone on the same cafe Wi-Fi) can READ it
            and even CHANGE it.
    HTTPS = the same message in a SEALED, TAMPER-PROOF ENVELOPE, delivered
            only after checking the receiver's government ID.

HTTPS = HTTP + TLS (Transport Layer Security). It gives three promises:

    Promise          Meaning                          Without it
    -------          -------                          ----------
    Encryption       nobody in between can READ it    cafe Wi-Fi sees your password
    Integrity        nobody in between can CHANGE it  someone swaps the bank account number
    Authentication   you really reached sbi.co.in     a fake look-alike site gets your login

THE CERTIFICATE = THE WEBSITE'S ID CARD
---------------------------------------
    Your Aadhaar is trusted because the GOVERNMENT issued it. A website's
    certificate is trusted because a CERTIFICATE AUTHORITY (CA) - like
    DigiCert or Let's Encrypt - issued it. Your computer ships with a list
    of CAs it trusts. The padlock in the browser means: "the ID card is
    valid, issued by a trusted CA, and matches this exact website name".

THE TLS HANDSHAKE (simplified)
------------------------------
    1. Client: "Hello, I want to talk securely to www.python.org"
    2. Server: "Here is my certificate (ID card)"
    3. Client checks: issued by a trusted CA? Not expired? Name matches?
    4. Both agree on a secret key that nobody else knows
    5. Normal HTTP from here on - but every byte is encrypted

SYNTAX
------
    https://...                          # requests does TLS for you
    requests.get(url, verify=True)       # default: check the certificate
    ssl.create_default_context()         # Python's "trusted CA" settings
    context.wrap_socket(sock, server_hostname=host)   # do TLS by hand

HOW TO RUN
----------
    python learning/06_http/07_https_and_security.py
Examples 1-2 work offline. Examples 3-4 need the internet and are skipped
if you are offline.
"""

import socket
import ssl

import requests

from shop_server import start_in_background

BASE_URL = start_in_background()


# ---------------------------------------------------------------
# Example 1: What a postcard looks like - plain HTTP is readable
# ---------------------------------------------------------------
print("--- Example 1: plain HTTP travels as readable text ---")

# Build (but don't send) a login request, and print the exact bytes that
# would cross the Wi-Fi.
login = requests.Request(
    "POST", BASE_URL + "/login",
    json={"name": "Priya", "password": "Priya@123"},
).prepare()

print(f"{login.method} {login.path_url} HTTP/1.1")
for name, value in login.headers.items():
    print(f"{name}: {value}")
print()
print(login.body.decode())
# POST /login HTTP/1.1
# Content-Length: 42
# Content-Type: application/json
#
# {"name": "Priya", "password": "Priya@123"}
print("^ Over http:// anyone between you and the server can read this.")
print("  Over https:// they only see random-looking bytes.")


# ---------------------------------------------------------------
# Example 2: Python's safety settings for HTTPS
# ---------------------------------------------------------------
print("\n--- Example 2: the default SSL context ---")

context = ssl.create_default_context()
print("Checks the certificate     :", context.verify_mode == ssl.CERT_REQUIRED)  # True
print("Checks the website name    :", context.check_hostname)                    # True
print("Oldest TLS version allowed :", context.minimum_version.name)             # TLSv1_2
print("Python's SSL library       :", ssl.OPENSSL_VERSION)


# ---------------------------------------------------------------
# Example 3 (online): Look at a real website's ID card
# ---------------------------------------------------------------
print("\n--- Example 3: a real certificate ---")

host = "www.python.org"
try:
    with socket.create_connection((host, 443), timeout=5) as raw_line:
        with context.wrap_socket(raw_line, server_hostname=host) as secure_line:
            cert = secure_line.getpeercert()
            subject = dict(pair[0] for pair in cert["subject"])
            issuer = dict(pair[0] for pair in cert["issuer"])
            print("Website name (CN):", subject.get("commonName"))      # www.python.org
            print("Issued by        :", issuer.get("organizationName"))
            print("Valid until      :", cert["notAfter"])
            print("TLS version used :", secure_line.version())         # TLSv1.3
    # On an office network the issuer may be your company: some office
    # firewalls open and re-seal HTTPS traffic to scan it.
except OSError as error:
    print("Skipped (no internet?):", type(error).__name__, error)


# ---------------------------------------------------------------
# Example 4 (online): A broken ID card is refused
# ---------------------------------------------------------------
print("\n--- Example 4: an expired certificate ---")

try:
    requests.get("https://expired.badssl.com/", timeout=5)
    print("Connected - this should not happen on a normal network!")
except requests.exceptions.SSLError:
    print("SSLError: certificate expired. requests refused to talk to it. Good!")
except requests.exceptions.RequestException as error:
    print("Skipped (no internet?):", type(error).__name__)


# ---------------------------------------------------------------
# COMMON MISTAKES
# ---------------------------------------------------------------
# 1. "Fixing" an SSLError with verify=False. That removes the ID check: you
#    may now be talking to an attacker. Find the real cause instead (wrong
#    URL, expired certificate, office proxy certificate not installed).
#
# 2. Thinking HTTPS hides everything. It hides the path, query, headers and
#    body - but the server's NAME (www.example.com) and how much data you
#    send are still visible to your internet provider.
#
# 3. Thinking HTTPS makes a website honest. A scam site can have a valid
#    padlock too. HTTPS proves WHO you are talking to - not that they are
#    good. Read the website name carefully (sbi.co.in vs sbi-co-in.net).
#
# Our chai shop uses plain http:// because it never leaves your computer
# (127.0.0.1). Anything that goes over a real network should use https://.


# ===============================================================
# PRACTICE ASSIGNMENTS  (write answers in learning/06_http/my_solutions/)
# ===============================================================
# 1. (Easy) Change Example 3 to look at the certificate of
#    www.google.com and www.wikipedia.org. Who issued each one?
#
# 2. (Easy) Make requests.get("https://wrong.host.badssl.com/") and catch
#    the error. Which of the three HTTPS promises is broken here?
#
# 3. (Medium) Write days_left(host) that returns how many days are left
#    before a site's certificate expires. Hint: ssl.cert_time_to_seconds()
#    and time.time().
#
# 4. (Medium) Write is_secure(url) that returns True only for https URLs,
#    and prints a warning for http URLs that are NOT 127.0.0.1/localhost.
#
# 5. (Hard) Write a tiny "certificate checker" that reads a list of 5
#    websites, prints issuer, expiry date and days left for each, and
#    marks any site with fewer than 30 days left as "RENEW SOON".
#
# 6. THINK AND WRITE (no code): you are on free railway-station Wi-Fi.
#    Which of these are safe and why? a) reading news on an https site
#    b) logging in to an http site c) online banking with the padlock
#    d) clicking "proceed anyway" on a certificate warning
