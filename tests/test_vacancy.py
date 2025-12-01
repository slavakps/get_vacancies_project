from models.vacancy import Vacancy


def test_vacancy_creation():
    v = Vacancy("Python Dev", "http://example.com", {"from": 100000, "to": 150000}, "Описание")
    assert v.title == "Python Dev"
    assert v.url == "http://example.com"
    assert v.salary == 100000
    assert v.description == "Описание"


def test_vacancy_salary_validation():
    v = Vacancy("Dev", "http://example.com", None, "...")
    assert v.salary == 0


def test_vacancy_comparison():
    v1 = Vacancy("A", "http://1.com", {"from": 100}, "")
    v2 = Vacancy("B", "http://2.com", {"from": 200}, "")
    assert v2 > v1
    assert v1 < v2
    assert not v1 == v2


def test_from_hh_dict():
    data = {
        "name": "Python",
        "alternate_url": "http://test.com",
        "salary": {"from": 50000},
        "snippet": {"responsibility": "Тест"},
    }
    v = Vacancy.from_hh_dict(data)
    assert v.title == "Python"
    assert v.salary == 50000
