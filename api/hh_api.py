from typing import Any, Dict, List

import requests

from .api_base import APIService


class HeadHunterAPI(APIService):
    """
    Класс для работы с API платформы hh.ru.
    Наследуется от абстрактного класса APIService.
    """

    def __init__(self, base_url: str = "https://api.hh.ru/vacancies"):
        """
        Инициализация API HH.
        :param base_url: базовый URL для API HH
        """
        super().__init__(base_url)
        self._headers = {"User-Agent": "HH-API-Client"}

    def _connect(self) -> requests.Response:
        """
        Приватный метод подключения к API.
        Отправляет тестовый GET-запрос на базовый URL.
        Проверяет статус-код ответа.
        """
        response = requests.get(self._base_url, headers=self._headers)

        if response.status_code != 200:
            raise ConnectionError(f"Ошибка подключения к API HH: статус-код {response.status_code}")

        return response

    def get_vacancies(self, query: str) -> List[Dict[str, Any]]:
        """
        Получение вакансий по ключевому слову.
        :param query: поисковый запрос
        :return: список словарей с вакансиями
        """
        # Проверка подключения перед отправкой реального запроса
        self._connect()

        params = {
            "text": query,
            "per_page": 50,
            "page": 0,
        }

        response = requests.get(self._base_url, params=params, headers=self._headers)

        if response.status_code != 200:
            raise ConnectionError(f"Ошибка получения данных: статус-код {response.status_code}")

        data = response.json()

        return data.get("items", [])
