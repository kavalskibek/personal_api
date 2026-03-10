import allure

from helpers.user_helper import UserHelper

@allure.suite('users')
@allure.title('Success create user')
def test_create_user_success():
    helper = UserHelper()
    user, response = helper.create_user(name="Ivan", username="vanya_qa")

    # JSONPlaceholder возвращает 201 при создании
    with allure.step('check status code'):
        assert response.status_code == 201
    with allure.step(f"Проверка имени созданного пользователя: {user.name}"):
        assert user.name == "Ivan"