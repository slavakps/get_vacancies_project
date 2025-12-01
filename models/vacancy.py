from __future__ import annotations

from typing import Any, Dict, Optional


class Vacancy:
    """
    Класс представляет вакансию, полученную с платформы.

    Атрибуты:
        title (str): Название вакансии.
        url (str): Ссылка на вакансию.
        salary (int): Зарплата в рублях. Если нет данных — 0.
        description (str): Краткое описание или требования.
    """

    __slots__ = ("title", "url", "salary", "description")

    def __init__(self, title: str, url: str, salary: Optional[Dict[str, Any]], description: str) -> None:
        self.title = self.__validate_title(title)
        self.url = self.__validate_url(url)
        self.salary = self.__validate_salary(salary)
        self.description = self.__validate_description(description)

    @staticmethod
    def __validate_title(value: Any) -> str:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Некорректное название вакансии")
        return value.strip()

    @staticmethod
    def __validate_url(value: Any) -> str:
        if not isinstance(value, str) or not value.startswith("http"):
            raise ValueError("Некорректная ссылка на вакансию")
        return value

    @staticmethod
    def __validate_salary(salary: Any) -> int:
        """
        salary — словарь формата:
        {
            "from": 100000,
            "to": 150000
        }
        """
        if salary is None:
            return 0
        if not isinstance(salary, dict):
            return 0

        frm = salary.get("from")
        to = salary.get("to")

        # Если указана нижняя граница
        if isinstance(frm, int):
            return frm

        # Если указана только верхняя граница
        if isinstance(to, int):
            return to

        return 0

    @staticmethod
    def __validate_description(value: Any) -> str:
        if not isinstance(value, str):
            return ""
        return value.strip()

    def to_dict(self) -> Dict[str, Any]:
        return {
            "title": self.title,
            "url": self.url,
            "salary": {"from": self.salary, "to": None},
            "description": self.description,
        }

    def __lt__(self, other: "Vacancy") -> bool:
        return self.salary < other.salary

    def __gt__(self, other: "Vacancy") -> bool:
        return self.salary > other.salary

    def __eq__(self, other: "Vacancy") -> bool:
        return self.salary == other.salary

    def __repr__(self) -> str:
        return f"Vacancy(title='{self.title}', salary={self.salary})"

    @staticmethod
    def from_hh_dict(data: Dict[str, Any]) -> "Vacancy":
        """
        Преобразует словарь от HH в объект Vacancy.
        """
        return Vacancy(
            title=data.get("name"),
            url=data.get("alternate_url"),
            salary=data.get("salary"),
            description=data.get("snippet", {}).get("responsibility", "") or "",
        )

    @staticmethod
    def cast_to_object_list(items: list[Dict[str, Any]]) -> list["Vacancy"]:
        """
        Преобразует список словарей в список объектов Vacancy.
        """
        return [Vacancy.from_hh_dict(v) for v in items]

    @staticmethod
    def from_dict(data: Dict[str, Any]) -> "Vacancy":
        """Создаёт объект Vacancy из словаря (используется при чтении JSON)."""
        return Vacancy(
            title=data["title"], url=data["url"], salary=data.get("salary"), description=data.get("description", "")
        )
