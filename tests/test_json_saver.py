from models.vacancy import Vacancy
from storage.json_saver import JSONSaver


def test_json_saver_add_and_get(tmp_path):
    filename = tmp_path / "test.json"
    saver = JSONSaver(str(filename))

    v = Vacancy("Python", "http://1", {"from": 100}, "desc")
    saver.add_vacancy(v)

    loaded = saver.get_vacancies()
    assert len(loaded) == 1
    assert loaded[0].title == "Python"


def test_json_no_duplicates(tmp_path):
    filename = tmp_path / "test.json"
    saver = JSONSaver(str(filename))

    v = Vacancy("Python", "http://1", {"from": 100}, "desc")
    saver.add_vacancy(v)
    saver.add_vacancy(v)

    loaded = saver.get_vacancies()
    assert len(loaded) == 1


def test_json_delete(tmp_path):
    filename = tmp_path / "test.json"
    saver = JSONSaver(str(filename))

    v = Vacancy("Python", "http://1", {"from": 100}, "desc")
    saver.add_vacancy(v)
    saver.delete_vacancy(v)

    loaded = saver.get_vacancies()
    assert len(loaded) == 0
