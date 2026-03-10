from api.base_client import BaseClient
from models.user_model import CreateUserResponse
import  allure
import json

class UserHelper(BaseClient):
    @allure.step('Create new user')
    def create_user(self, name, username):
        payload = {"name": name, "username": username}
        response = self._post("/users", payload)

        allure.attach(
            body = json.dumps(response.json(), indent = 4),
            name  = 'Response JSON',
            attachment_type=allure.attachment_type.JSON,
        )
        # Если всё-таки что-то пойдет не так, мы увидим статус
        if response.status_code not in [200, 201]:
            raise Exception(f"Ошибка сервера: {response.status_code}")

        validated_data = CreateUserResponse.model_validate(response.json())
        return validated_data, response