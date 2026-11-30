import requests
BASE_URL = "https://jsonplaceholder.typicode.com"
# Function to explain HTTP status codes
def explain_status(code):
    messages = {
        200: "OK - Request successful",
        201: "Created - Resource created successfully",
        400: "Bad Request - Invalid request",
        401: "Unauthorized - Authentication required",
        404: "Not Found - Resource does not exist",
        500: "Internal Server Error - Server problem"
    }
    return messages.get(code, "Unknown status code")
# 1. GET - Fetch first 5 users
response = requests.get(f"{BASE_URL}/users")
if response.status_code == 200:
    users = response.json()
    for user in users[:5]:
        print(f"{user['id']} - {user['name']} - {user['email']}")
# 2. POST - Create a new post
post_data = {
    "title": "My First Post",
    "body": "This is a sample post.",
    "userId": 1
}
response = requests.post(f"{BASE_URL}/posts", json=post_data)
print(f"\nPOST: {response.status_code}, id: {response.json()['id']}")
# 3. PUT - Update the entire post
put_data = {
    "id": 1,
    "title": "Updated Title",
    "body": "Updated post content",
    "userId": 1
}
put_response = requests.put(f"{BASE_URL}/posts/1", json=put_data)
# 4. PATCH - Update part of the post
patch_data = {
    "title": "Partially Updated Title"
}
patch_response = requests.patch(
    f"{BASE_URL}/posts/1",
    json=patch_data
)
# 5. DELETE - Delete post
delete_response = requests.delete(f"{BASE_URL}/posts/1")
print(
    f"PUT: {put_response.status_code} | "
    f"PATCH: {patch_response.status_code} | "
    f"DELETE: {delete_response.status_code}"
)
# 6. GET - Check a non-existing post
response = requests.get(f"{BASE_URL}/posts/9999")
if response.status_code == 404:
    print(f"GET /posts/9999 -> {response.status_code} Not found")
# 7. Explain status codes
print("\nStatus Code Explanations:")
for code in [200, 201, 400, 401, 404, 500]:
    print(f"{code}: {explain_status(code)}")
