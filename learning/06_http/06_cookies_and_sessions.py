r"""
LESSON 6: COOKIES AND SESSIONS - HOW A FORGETFUL SERVER REMEMBERS YOU
=====================================================================

REAL LIFE IDEA
--------------
HTTP is STATELESS: every request is a stranger. The server does not
remember that you logged in one second ago - like a busy railway enquiry
counter that answers each question without remembering your face.

So how does Amazon keep you logged in? The same way a hospital does:

    1. At reception you give your name once.             -> POST /login
    2. They write your details in THEIR register and     -> server stores a SESSION
       hand you a TOKEN SLIP: "No. 4821".                -> Set-Cookie: session=4821
    3. Every time you go to a counter, you show the      -> Cookie: session=4821
       slip. They look up 4821 in the register and
       know it is you.
    4. When you leave, they cross out 4821.              -> POST /logout

    The slip      = the COOKIE  (kept by the browser, sent back every time)
    The register  = the SESSION (kept by the server)

    Lose the slip -> they don't know you (401).  Someone steals your slip ->
    they ARE you to the hospital. That is why cookies must be protected.

SYNTAX
------
    Server -> client (response header):
        Set-Cookie: session=4821; Path=/; HttpOnly; SameSite=Lax; Max-Age=3600

    Client -> server (request header, on every later request):
        Cookie: session=4821

    Cookie settings (after the "name=value"):
        Path=/          send it for every page of this site
        Max-Age=3600    forget it after 1 hour (Max-Age=0 = delete now)
        HttpOnly        JavaScript on the page cannot read it (stops thieves)
        Secure          only send it over HTTPS
        SameSite=Lax    don't send it when OTHER websites make the request

    requests:
        response.cookies              # cookies the server gave you
        requests.get(url, cookies={"session": "4821"})   # send one by hand
        session = requests.Session()  # remembers cookies, like a browser

HOW TO RUN
----------
    python learning/06_http/06_cookies_and_sessions.py
"""

import requests

from shop_server import start_in_background

BASE_URL = start_in_background()


# ---------------------------------------------------------------
# Example 1: Stateless - the server doesn't know you
# ---------------------------------------------------------------
print("--- Example 1: who am I? ---")
response = requests.get(BASE_URL + "/me")
print(response.status_code, response.json()["error"])
# 401 I don't know you. Log in first (POST /login).


# ---------------------------------------------------------------
# Example 2: Log in - the server hands you a slip
# ---------------------------------------------------------------
print("\n--- Example 2: login gives a cookie ---")
response = requests.post(BASE_URL + "/login", json={"name": "Priya"})
print(response.status_code, response.json()["message"])     # 200 Welcome, Priya!
print("Set-Cookie header:", response.headers["Set-Cookie"])
# Set-Cookie header: session=1f3a...; Path=/; HttpOnly; SameSite=Lax

token = response.cookies["session"]      # requests reads the slip for us
print("My slip number   :", token)


# ---------------------------------------------------------------
# Example 3: Plain requests.get() throws the slip away
# ---------------------------------------------------------------
print("\n--- Example 3: forgetting the slip ---")
response = requests.get(BASE_URL + "/me")          # a brand-new stranger again
print("Without the cookie:", response.status_code)  # 401


# ---------------------------------------------------------------
# Example 4: Show the slip by hand
# ---------------------------------------------------------------
print("\n--- Example 4: sending the cookie ourselves ---")
response = requests.get(BASE_URL + "/me", cookies={"session": token})
print("With the cookie   :", response.status_code, response.json())   # 200 {'name': 'Priya'}

# What actually travelled? Ask /echo:
echo = requests.get(BASE_URL + "/echo", cookies={"session": token}).json()
print("Header the server saw -> Cookie:", echo["headers"]["Cookie"])  # session=1f3a...


# ---------------------------------------------------------------
# Example 5: requests.Session() - behaves like a browser
# ---------------------------------------------------------------
print("\n--- Example 5: a Session keeps the slip for you ---")
browser = requests.Session()           # one Session = one "browser tab"

browser.post(BASE_URL + "/login", json={"name": "Arun"})
print("Logged in   :", browser.get(BASE_URL + "/me").json())   # {'name': 'Arun'}
print("Cookie jar  :", dict(browser.cookies))                  # {'session': '...'}

browser.post(BASE_URL + "/logout")     # server crosses out the slip, says Max-Age=0
print("After logout:", browser.get(BASE_URL + "/me").status_code)   # 401
print("Cookie jar  :", dict(browser.cookies))                  # {} - deleted


# ---------------------------------------------------------------
# Example 6: Two people, two sessions
# ---------------------------------------------------------------
print("\n--- Example 6: each Session is its own person ---")
priya = requests.Session()
meena = requests.Session()
priya.post(BASE_URL + "/login", json={"name": "Priya"})
meena.post(BASE_URL + "/login", json={"name": "Meena"})
print("Priya's tab:", priya.get(BASE_URL + "/me").json()["name"])   # Priya
print("Meena's tab:", meena.get(BASE_URL + "/me").json()["name"])   # Meena


# ---------------------------------------------------------------
# COMMON MISTAKES
# ---------------------------------------------------------------
# 1. Using requests.get()/post() for a logged-in flow (Example 3). Each call
#    starts fresh. Use one requests.Session() for the whole flow.
#
# 2. Storing the user's name or "is_admin=true" INSIDE the cookie. The user
#    can edit cookies in the browser (F12 -> Application -> Cookies) and
#    make themselves admin. Store only a random token; keep the real data
#    on the server (the register).
#
# 3. Printing or logging session tokens. A token is as good as a password
#    until it expires.
#
# Cookies vs tokens: mobile apps and APIs often send a token in the
# Authorization header instead (lesson 5, the kitchen). Same idea - a slip
# that proves who you are - carried in a different pocket. Topic 7 (REST
# API) uses that style.


# ===============================================================
# PRACTICE ASSIGNMENTS  (write answers in learning/06_http/my_solutions/)
# ===============================================================
# 1. (Easy) Log in as "Karthik" with a Session and print /me. Then print
#    the cookie jar.
#
# 2. (Easy) Log in, copy the token, log out, then try GET /me with the OLD
#    token sent by hand (cookies=). What status code? Why?
#
# 3. (Medium) Log in with requests.post (no Session), then use /echo to
#    prove that the next requests.get() sends NO Cookie header.
#
# 4. (Medium) Write login(name) that returns a logged-in Session, and
#    whoami(session) that returns the name or None. Test both with two
#    different people at the same time.
#
# 5. (Hard) Write a class ShopCustomer (OOPS revision!) that holds its own
#    Session: ShopCustomer("Priya") logs in on creation, has methods
#    whoami(), order(item_id, quantity) and leave() (logs out). Create two
#    customers and show they never mix up.
#
# 6. THINK AND WRITE (no code): open a site you are logged in to, press
#    F12 -> Application -> Cookies. Find the cookie that looks like a
#    session. Which settings (HttpOnly, Secure, SameSite, Expires) does it
#    have, and why do you think the site chose them?
