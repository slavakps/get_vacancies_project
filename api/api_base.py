from abc import ABC, abstractmethod
from typing import Any, Dict, List


class APIService(ABC):
    """
    Абстрактный класс для работы с API сервиса вакансий.
    Определяет структуру взаимодействия с API.
    """

    def __init__(self, base_url: str):
        """
        Инициализация базового URL.
        :param base_url: базовый URL API сервиса
        """
        self._base_url = base_url

    @abstractmethod
    def _connect(self) -> Any:
        """
        Приватный метод подключения к API.
        Должен отправить запрос на базовый URL и вернуть ответ.
        """
        pass

    @abstractmethod
    def get_vacancies(self, query: str) -> List[Dict[str, Any]]:
        """
        Абстрактный метод для получения списка вакансий.
        :param query: ключевое слово для поиска вакансий
        :return: список словарей с вакансиями
        """
        pass
