import httpx
from tools.fakers import get_random_email



# Создаем нового пользователя
create_user_payload = {
  "email": get_random_email(),
  "password": "string",
  "lastName": "string",
  "firstName": "string",
  "middleName": "string"
}

create_response = httpx.post("http://localhost:8000/api/v1/users", json=create_user_payload )
create_response_data = create_response.json()

print("Status Code:", create_response.status_code)
print("Create Response:", create_response.json())


# Логиним нового пользователя

login_payload = {

  "email": create_user_payload ['email'],
  "password": create_user_payload ['password']
}

login_response = httpx.post("http://localhost:8000/api/v1/authentication/login", json=login_payload)
login_response_data = login_response.json()

print("Login Data:", login_response_data)

# Получаем данные пользователя
get_user_headers = {
    "Authorization": f"Bearer {login_response_data['token']['accessToken']}"
}
get_user_response = httpx.get(
    f"http://localhost:8000/api/v1/users/{create_response_data['user']['id']}",
    headers=get_user_headers
)
get_user_response_data = get_user_response.json()
print('Get user data:', get_user_response_data)


# Удаляем юзера
delete_user_headers = {
    "Authorization": f"Bearer {login_response_data['token']['accessToken']}"
}
delete_user_response = httpx.delete(
    f"http://localhost:8000/api/v1/users/{create_response_data['user']['id']}",
    headers=delete_user_headers
)
delete_user_response_data = delete_user_response.json()
print('Delete user data:', delete_user_response_data)