import pytest
import os
import shutil


@pytest.fixture(scope="session", autouse=True)
def create_allure_environment():
    # Путь к папке с результатами
    allure_dir = "allure-results"

    # Ждем завершения тестов и создаем файл
    yield

    if os.path.exists(allure_dir):
        with open(f"{allure_dir}/environment.properties", "w") as f:
            f.write("Environment=JSONPlaceholder\n")
            f.write("Platform=Windows 10\n")  # Или твоя ОС
            f.write(f"Python_Version={os.sys.version.split()[0]}\n")
            f.write("Project=QA_Automation_Mentoring\n")