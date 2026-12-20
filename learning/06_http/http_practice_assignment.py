#(Easy) Change Example 1 to ask for /menu/3. Which item is it, and what  is the Content-Length of the response?
import socket
from shop_server import HOST, PORT, start_in_background
BASE_URL = start_in_background()
print("\n===== WELCOME TO CHAI SHOP =====")
print("\n--- Example 1: a request typed by hand ---")
request_text=(
    "GET /menu/4 HTTP/1.1\r\n"           # request line
    f"Host: {HOST}:{PORT}\r\n"          # header: which shop
    "Connection: close\r\n"             # header: hang up after answering
    "\r\n"                              # empty line: "I am done talking"
    )
print("we send:")
print(request_text)
with socket.create_connection((HOST, PORT)) as phone_line:
    phone_line.sendall(request_text.encode("ascii"))
    response_bytes = b""
    while True:
        chunk = phone_line.recv(1024)
        if not chunk:
            break
        response_bytes += chunk
print("WE GET BACK:")
print(response_bytes.decode("utf-8"))
import requests

response = requests.get(BASE_URL + "/menu")

items = response.json()

for item in items:
    if item["price"] < 25:
        print(item)