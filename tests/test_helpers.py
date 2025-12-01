from models.vacancy import Vacancy
from utils.helpers import filter_by_keywords, filter_by_salary_range, get_top_n, sort_vacancies


def create_demo_vacancies():
    return [
        Vacancy("Python Dev", "http://1", {"from": 100}, "backend developer"),
        Vacancy("Java Dev", "http://2", {"from": 200}, "spring developer"),
        Vacancy("Python Junior", "http://3", {"from": 50}, "работа с python"),
    ]


def test_filter_by_keywords():
    vacancies = create_demo_vacancies()
    result = filter_by_keywords(vacancies, ["python"])
    assert len(result) == 2


def test_filter_by_salary_range():
    vacancies = create_demo_vacancies()
    result = filter_by_salary_range(vacancies, 80, 300)
    assert len(result) == 2


def test_sort_vacancies():
    vacancies = create_demo_vacancies()
    sorted_v = sort_vacancies(vacancies)
    assert sorted_v[0].salary == 200


def test_top_n():
    vacancies = create_demo_vacancies()
    top = get_top_n(vacancies, 1)
    assert len(top) == 1
