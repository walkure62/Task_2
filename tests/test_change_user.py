import allure
from api.user_api import UserApi
from helper import UserHelper
from consts import ErrorMessages


class TestChangeUser:
    
    @allure.description("Изменение данных пользователя с валидными данными")
    def test_success_change_user(self, created_user, updated_user_data):
        response = UserApi.change_user(created_user["token"], updated_user_data)
        json_response = response.json()
        
        assert response.status_code == 200
        assert json_response["success"] == True
        assert "user" in json_response
        assert json_response["user"]["email"] == updated_user_data["email"]
        assert json_response["user"]["name"] == updated_user_data["name"]
    
    @allure.description("Изменение только имени пользователя")
    def test_success_change_only_name(self, created_user, updated_user_data):
        new_name = updated_user_data["name"]
        change_data = {"name": new_name}
        
        response = UserApi.change_user(created_user["token"], change_data)
        json_response = response.json()
        
        assert response.status_code == 200
        assert json_response["success"] == True
        assert json_response["user"]["name"] == new_name
        assert json_response["user"]["email"] == created_user["user_data"]["email"]
    
    @allure.description("Изменение только email пользователя")
    def test_success_change_only_email(self, created_user, updated_user_data):
        new_email = updated_user_data["email"]
        change_data = {"email": new_email}
        
        response = UserApi.change_user(created_user["token"], change_data)
        json_response = response.json()
        
        assert response.status_code == 200
        assert json_response["success"] == True
        assert json_response["user"]["email"] == new_email
        assert json_response["user"]["name"] == created_user["user_data"]["name"]
    
    @allure.description("Нельзя изменить данные пользователя без авторизации")
    def test_cannot_change_user_without_authorization(self, updated_user_data):
        response = UserApi.change_user("", updated_user_data)
        json_response = response.json()
        
        assert response.status_code == 401
        assert json_response["success"] == False
        assert ErrorMessages.YOU_SHOULD_BE_AUTHORISED in json_response["message"]
    
    @allure.description("Нельзя изменить email на уже существующий")
    def test_cannot_change_to_existing_email(self, request, user_data, updated_user_data):
        second_user_data = updated_user_data
        
        response_1 = UserApi.create_user(user_data)
        token_1 = response_1.json()['accessToken']
        UserHelper.register_user_for_cleanup(request, token_1)
        
        response_2 = UserApi.create_user(second_user_data)
        token_2 = response_2.json()['accessToken']
        UserHelper.register_user_for_cleanup(request, token_2)
        
        existing_email = second_user_data["email"]
        change_data = {"email": existing_email, "name": user_data["name"]}
        response_3 = UserApi.change_user(token_1, change_data)
        json_response = response_3.json()
        
        assert response_3.status_code == 403
        assert json_response["success"] == False
        assert ErrorMessages.USER_WITH_SUCH_EMAIL_ALREADY_EXISTS in json_response["message"]
