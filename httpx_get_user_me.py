import httpx

login_data = {
  "email": "anna@example.com",
  "password": "qwerty123"
}

login_response = httpx.post("http://localhost:8000/api/v1/authentication/login",  json=login_data)
login_response_data = login_response.json()

print("Status Code:", login_response.status_code)
print("Login Response:", login_response.json())


access_token = login_response_data["token"]["accessToken"]


headers = {
    "Authorization":  f"Bearer {access_token}"
}

auth_response = httpx.get("http://localhost:8000/api/v1/users/me", headers=headers)
auth_response_data = auth_response.json()

print("Status Code:", auth_response.status_code)
print("Auth Response:", auth_response.json())
