import pytest
import requests

from helpers import generate_user_data
from urls import (REGISTER_USER_URL, LOGIN_USER_URL, USER_URL, INGREDIENTS_URL)


@pytest.fixture
def user_data():
    data = generate_user_data()

    cleanup_data = data.copy()

    yield data

    login_response = requests.post(
        LOGIN_USER_URL,
        json={'email': cleanup_data['email'], 'password': cleanup_data['password']}
    )

    if login_response.status_code == 200:
        access_token = login_response.json().get('accessToken')

        if access_token:
            requests.delete(USER_URL, headers={'Authorization': access_token})


@pytest.fixture
def registered_user(user_data):
    response = requests.post(REGISTER_USER_URL, json=user_data)

    response_data = response.json()

    return {'user_data': user_data, 'access_token': response_data.get('accessToken')}


@pytest.fixture
def ingredient_ids():
    response = requests.get(INGREDIENTS_URL)

    assert response.status_code == 200

    ingredients = response.json()['data']

    return [ingredients[0]['_id'], ingredients[1]['_id']]