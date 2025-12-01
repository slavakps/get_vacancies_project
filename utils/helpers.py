from __future__ import annotations

from typing import List

from models.vacancy import Vacancy


def filter_by_keywords(vacancies: List[Vacancy], keywords: List[str]) -> List[Vacancy]:
    """
    Фильтрует вакансии по наличию хотя бы одного ключевого слова
    в названии или описании.
    """
    if not keywords:
        return vacancies

    result = []
    for v in vacancies:
        text = (v.title + " " + v.description).lower()
        if any(word.lower() in text for word in keywords):
            result.append(v)

    return result


def filter_by_salary_range(vacancies: List[Vacancy], min_salary: int, max_salary: int) -> List[Vacancy]:
    """
    Возвращает вакансии, зарплата которых находится
    в указанном диапазоне.
    """
    result = []
    for v in vacancies:
        if min_salary <= v.salary <= max_salary:
            result.append(v)
    return result


def sort_vacancies(vacancies: List[Vacancy], reverse: bool = True) -> List[Vacancy]:
    """
    Сортирует вакансии по зарплате.
    По умолчанию — по убыванию.
    """
    return sorted(vacancies, reverse=reverse)


def get_top_n(vacancies: List[Vacancy], n: int) -> List[Vacancy]:
    """
    Возвращает первые N вакансий.
    """
    return vacancies[:n]
