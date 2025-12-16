import requests

API_URL = "http://localhost:8001/api"

# ====== Пользователи ======
def get_users():
    resp = requests.get(f"{API_URL}/users/")
    return resp.json()

def get_user(user_id):
    resp = requests.get(f"{API_URL}/users/{user_id}/")
    return resp.json()

def create_user(data):
    resp = requests.post(f"{API_URL}/users/", json=data)
    return resp.json()

def update_user(user_id, data):
    resp = requests.put(f"{API_URL}/users/{user_id}/", json=data)
    return resp.json()

def delete_user(user_id):
    resp = requests.delete(f"{API_URL}/users/{user_id}/")
    return resp.status_code

# ====== Товары / Items ======
def get_items():
    r = requests.get(f"{API_URL}/items/")
    return r.json()

def get_item(item_id):
    r = requests.get(f"{API_URL}/items/{item_id}/")
    return r.json() if r.status_code == 200 else None

def create_item(data):
    r = requests.post(f"{API_URL}/items/add/", json=data)
    return r.json() if r.status_code == 201 else r.text

def update_item(item_id, data):
    r = requests.put(f"{API_URL}/items/update/{item_id}/", json=data)
    return r.json() if r.status_code == 200 else r.text

def delete_item(item_id):
    r = requests.delete(f"{API_URL}/items/delete/{item_id}/")
    return r.status_code

# ====== Orders ======

def create_order(data):
    resp = requests.post(f"{API_URL}/orders/", json=data)
    return resp.json()

def login_request(data):
    resp = requests.post(f"{API_URL}/auth/login/", json=data)
    if resp.status_code == 200:
        return resp.json()
    return {"detail": "Неверный логин или пароль"}