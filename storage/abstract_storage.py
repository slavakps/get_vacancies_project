from __future__ import annotations

from abc import ABC, abstractmethod
from typing import List

from models.vacancy import Vacancy


class AbstractStorage(ABC):
    """
    Абстрактный класс для работы с хранилищем вакансий.
    Задаёт интерфейс для добавления, получения и удаления вакансий.
    """

    @abstractmethod
    def add_vacancy(self, vacancy: Vacancy) -> None:
        """
        Добавляет вакансию в хранилище.
        """
        pass

    @abstractmethod
    def get_vacancies(self, keyword: str | None = None) -> List[Vacancy]:
        """
        Возвращает список вакансий.
        Если указан keyword — фильтрует по ключевому слову.
        """
        pass

    @abstractmethod
    def delete_vacancy(self, vacancy: Vacancy) -> None:
        """
        Удаляет вакансию из хранилища.
        """
        pass
