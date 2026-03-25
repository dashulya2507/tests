import requests
import pytest

BASE_URL = "https://cloud-api.yandex.net/v1/disk/resources"


TOKEN = "y0__xCyve3qAxjblgMg66G8zxQkn1znU4N9Onm2yasLNg8LuTEliQ"

def create_folder(folder_name):
    """Создаём папку на Яндекс.Диске"""
    headers = {"Authorization": f"OAuth {TOKEN}"}
    params = {"path": folder_name}
    return requests.put(BASE_URL, headers=headers, params=params)


# Положительный тест: создаём папку
def test_create_folder_success():
    folder_name = "test_folder_pytest"
    response = create_folder(folder_name)
    # Код ответа 201 или 409 (если папка уже есть)
    assert response.status_code in [201, 409]


# Отрицательный тест: некорректное имя
def test_create_folder_error():
    folder_name = ""  # пустое имя → ошибка
    response = create_folder(folder_name)
    assert response.status_code >= 400