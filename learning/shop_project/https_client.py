import urllib.request

url = "https://example.com"

try:
    response = urllib.request.urlopen(url)

    print("Connection successful!")
    print("Status:", response.status)
    print("URL:", response.url)

    data = response.read().decode("utf-8")
    print(data[:500])

    response.close()

except Exception as e:
    print("Connection failed:", e)