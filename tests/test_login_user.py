import allure
import requests

from data import (INVALID_LOGIN_DATA, INCORRECT_LOGIN_MESSAGE)
from urls import LOGIN_USER_URL


@allure.feature('Логин пользователя')
class TestLoginUser:

    @allure.title('Вход под существующим пользователем')
    def test_login_registered_user_success(self, registered_user):
        response = requests.post(
            LOGIN_USER_URL,
            json={'email': registered_user['user_data']['email'], 'password': registered_user['user_data']['password']})

        response_data = response.json()

        assert response.status_code == 200
        assert response_data['success'] is True
        assert response_data['user']['email'] == registered_user['user_data']['email']
        assert response_data['user']['name'] == registered_user['user_data']['name']
        assert 'accessToken' in response_data
        assert 'refreshToken' in response_data

    @allure.title('Вход с неверным логином и паролем')
    def test_login_with_invalid_credentials_returns_error(self):
        response = requests.post(LOGIN_USER_URL, json=INVALID_LOGIN_DATA)

        response_data = response.json()

        assert response.status_code == 401
        assert response_data['success'] is False
        assert response_data['message'] == INCORRECT_LOGIN_MESSAGE