import requests

BASE = "https://jsonplaceholder.typicode.com"


def explain_status(code):
    messages = {
        200: "OK - request succeeded",
        201: "Created - new resource created",
        400: "Bad request - check what you sent",
        401: "Unauthorized - missing or wrong credentials",
        404: "Not found",
        500: "Server error - try again later",
    }
    return messages.get(code, "Unknown status code")


users = requests.get(f"{BASE}/users", timeout=5).json()
for u in users[:5]:
    print(f"{u['id']} - {u['name']} - {u['email']}")

body = {"title": "foo", "body": "bar", "userId": 1}
r = requests.post(f"{BASE}/posts", json=body, timeout=5)
print(f"POST: {r.status_code}, id: {r.json()['id']}")

put = requests.put(f"{BASE}/posts/1", json={"id": 1, "title": "new", "body": "text", "userId": 1}, timeout=5)
patch = requests.patch(f"{BASE}/posts/1", json={"title": "patched"}, timeout=5)
delete = requests.delete(f"{BASE}/posts/1", timeout=5)
print(f"PUT: {put.status_code} | PATCH: {patch.status_code} | DELETE: {delete.status_code}")

r = requests.get(f"{BASE}/posts/9999", timeout=5)
print(f"GET /posts/9999 -> {r.status_code} {explain_status(r.status_code)}")
