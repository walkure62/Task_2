from faker import Faker

from api.user_api import UserApi
from api.order_api import OrderApi
from helper import generate_random_string, UserHelper

import pytest

@pytest.fixture
def user_data():
    password = generate_random_string(10)
    fake_ru = Faker('ru_RU')
    
    user_data = {
        "email": fake_ru.email(),
        "password": password,
        "name": fake_ru.user_name()
    }
    
    return user_data

@pytest.fixture
def created_user(request, user_data):
    response = UserApi.create_user(user_data)
    token = response.json()['accessToken']
    refreshToken = response.json()['refreshToken']
    UserHelper.register_user_for_cleanup(request, token)
    
    return {
        'user_data': user_data,
        'token': token,
        'refreshToken': refreshToken,
        'response': response
    }

@pytest.fixture(autouse=True)
def cleanup_user_after_test(request):
    yield
    
    def fin():
        if hasattr(request, 'instance') and request.instance is not None and hasattr(request.instance, 'created_users'):
            for token in request.instance.created_users:
                UserApi.delete_user(token)
                print(f"Пользователь с токеном {token} удален")
        elif hasattr(request, 'created_users'):
            for token in request.created_users:
                UserApi.delete_user(token)
                print(f"Пользователь с токеном {token} удален")
    
    request.addfinalizer(fin)

@pytest.fixture
def updated_user_data():
    password = generate_random_string(10)
    fake_ru = Faker('ru_RU')
    
    updated_user_data = {
        "email": fake_ru.email(),
        "password": password,
        "name": fake_ru.user_name()
    }
    
    return updated_user_data

@pytest.fixture
def ingredients():
    response = OrderApi.get_ingredients()
    data = response.json()
    return [ingredient["_id"] for ingredient in data["data"][:2]]
