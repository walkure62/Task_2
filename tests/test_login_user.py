import allure
import pytest
from api import user_api
from api.user_api import UserApi
from helper import ChangeTestData, UserHelper
from consts import ErrorMessages


class TestLoginUser:
    
    @allure.description("Авторизация существующего пользователя с валидными данными. В ответе возвращаются accessToken.")
    def test_success_login_user(self, created_user):
        login_data = UserHelper.get_login_password(created_user)
        response = UserApi.login_user(login_data)
        json_response = response.json()
        
        assert response.status_code == 200
        assert json_response["success"] == True
        assert "accessToken" in json_response
        assert json_response["accessToken"] is not None
        assert len(json_response["accessToken"]) > 0
        assert "refreshToken" in json_response
        assert json_response["refreshToken"] is not None
        assert len(json_response["refreshToken"]) > 0
        assert "user" in json_response
        assert json_response["user"]["email"] == created_user["user_data"]["email"]
        assert json_response["user"]["name"] == created_user["user_data"]["name"]
    
    @allure.description("Нельзя авторизоваться с неправильным паролем или логином")
    @pytest.mark.parametrize('key', [
                                    ('email'),
                                    ('password')
                                    ])     
    def test_wrong_login_or_password_error(self, created_user, key):
        wrong_data = ChangeTestData.modify_create_body(key, "wrong_login_or_password", created_user["user_data"])
        response = UserApi.login_user(wrong_data)
        
        assert response.status_code == 401
        assert ErrorMessages.EMAIL_OR_PASSWORD_ARE_INCORRECT in response.json()["message"]
    
    @allure.description("Все поля. в форме авторизации являются обязательными. Возвращается ошибка, если не заполнено обязательное поле")    
    @pytest.mark.parametrize('key', [
                                    ('email'),
                                    ('password')
                                    ])    
    def test_authorization_requires_all_fields(self, created_user, key):
        wrong_data = ChangeTestData.delete_key_body(key, created_user["user_data"])
        response = UserApi.login_user(wrong_data)
        
        assert response.status_code == 401
        assert ErrorMessages.EMAIL_OR_PASSWORD_ARE_INCORRECT in response.json()["message"]

