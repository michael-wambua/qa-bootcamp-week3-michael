import requests

r = requests.get("https://api.practicesoftwaretesting.com/products", timeout=10)

print("Status code:", r.status_code)
print("Total:", r.json()["total"])