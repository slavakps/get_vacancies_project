from __future__ import annotations

import json
import os
from typing import List

from models.vacancy import Vacancy

from .abstract_storage import AbstractStorage


class JSONSaver(AbstractStorage):
    """
    Класс для работы с вакансиями в JSON-файле.
    """

    def __init__(self, filename: str = "vacancies.json") -> None:
        self._filename = filename

    def _load_data(self) -> List[Vacancy]:
        """Загружает вакансии из JSON-файла."""
        if not os.path.exists(self._filename):
            return []
        with open(self._filename, "r", encoding="utf-8") as file:
            data = json.load(file)
            return [Vacancy.from_dict(v) for v in data]

    def _save_data(self, vacancies: List[Vacancy]) -> None:
        """Сохраняет вакансии в JSON-файл."""
        with open(self._filename, "w", encoding="utf-8") as file:
            json.dump([v.to_dict() for v in vacancies], file, ensure_ascii=False, indent=4)

    def add_vacancy(self, vacancy: Vacancy) -> None:
        """Добавляет вакансию, предотвращая дубликаты."""
        vacancies = self.get_vacancies()

        if vacancy.to_dict() not in [v.to_dict() for v in vacancies]:
            vacancies.append(vacancy)

        self._save_data(vacancies)

    def get_vacancies(self) -> List[Vacancy]:
        """Возвращает все вакансии из файла."""
        return self._load_data()

    def delete_vacancy(self, vacancy: Vacancy) -> None:
        """Удаляет вакансию по совпадению всех полей."""
        vacancies = self.get_vacancies()

        vacancies = [v for v in vacancies if v.to_dict() != vacancy.to_dict()]

        self._save_data(vacancies)
