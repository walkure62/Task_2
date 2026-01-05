import allure
import pytest
from api.user_api import UserApi
from helper import ChangeTestData, UserHelper
from consts import ErrorMessages

class TestCreateUser:
    
    @allure.description("Создание пользователя с валидными данными")
    def test_success_create_courier(self, request, user_data):
        response = UserApi.create_user(user_data)
        token = response.json()['accessToken']
        refreshToken = response.json()['refreshToken']
        UserHelper.register_user_for_cleanup(request, token) 
        
        assert response.status_code == 200
        assert response.json() == {"success": True,
                                    "user": {
                                        "email": f'{user_data["email"]}',
                                        "name": f'{user_data["name"]}'
                                    },
                                    "accessToken": f'{token}',
                                    "refreshToken": f'{refreshToken}'
                                    }
        
    @allure.description("Нельзя создать пользователя, который уже зарегистрирован")    
    def test_cannot_create_two_identical_users(self, request, user_data):
        data = user_data
        response_1 = UserApi.create_user(data)
        token_1 = response_1.json()['accessToken']
        UserHelper.register_user_for_cleanup(request, token_1) 
        
        response_2 = UserApi.create_user(data)
        
        assert response_2.status_code == 403
        assert ErrorMessages.USER_ALREADY_EXISTS in response_2.json()["message"]

    @allure.description("Все поля при создании пользователя обязательны для заполнения. Нельзя создать пользователя, если незаполнено одно из полей")
    @pytest.mark.parametrize('key', [
                                    ('email'),
                                    ('password'),
                                    ('name')
                                    ])     
    def test_create_requires_all_fields(self, user_data, key):
        data = ChangeTestData.delete_key_body(key, user_data)
        response = UserApi.create_user(data)
        
        assert response.status_code == 403
        assert ErrorMessages.EMAIL_PASSWORD_NAME_ARE_REQUIRED_FIELDS in response.json()["message"]
