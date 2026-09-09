import allure
import pytest

from api import StellarBurgersAPI
from data import (USER_ALREADY_EXISTS_MESSAGE, REQUIRED_FIELDS_MESSAGE)


@allure.feature('Создание пользователя')
class TestCreateUser:

    @allure.title('Создание уникального пользователя')
    def test_create_unique_user_success(self, user_data):
        response = StellarBurgersAPI.register_user(user_data)

        response_data = response.json()

        assert response.status_code == 200
        assert response_data['success'] is True
        assert response_data['user']['email'] == user_data['email']
        assert response_data['user']['name'] == user_data['name']
        assert 'accessToken' in response_data
        assert 'refreshToken' in response_data

    @allure.title('Создание пользователя, который уже зарегистрирован')
    def test_create_existing_user_returns_error(self, registered_user):
        response = StellarBurgersAPI.register_user(registered_user['user_data'])

        response_data = response.json()

        assert response.status_code == 403
        assert response_data['success'] is False
        assert response_data['message'] == USER_ALREADY_EXISTS_MESSAGE

    @allure.title('Создание пользователя без обязательного поля: {missing_field}')
    @pytest.mark.parametrize(
        'missing_field',
        ['email', 'password', 'name']
    )
    def test_create_user_without_required_field_returns_error(self, user_data, missing_field):
        incomplete_data = user_data.copy()
        incomplete_data.pop(missing_field)

        response = StellarBurgersAPI.register_user(incomplete_data)

        response_data = response.json()

        assert response.status_code == 403
        assert response_data['success'] is False
        assert response_data['message'] == REQUIRED_FIELDS_MESSAGE