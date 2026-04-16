import random
import string
import requests

def generate_random_string(length):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

def register_new_courier(base_url):
    """Возвращает (login, password, first_name) или пустой список при ошибке"""
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)
    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }
    response = requests.post(f'{base_url}/api/v1/courier', data=payload)
    if response.status_code == 201:
        return [login, password, first_name]
    return []