from api.hh_api import HeadHunterAPI
from models.vacancy import Vacancy
from storage.json_saver import JSONSaver
from utils.helpers import filter_by_keywords, filter_by_salary_range, get_top_n, sort_vacancies


def user_interaction() -> None:
    """
    Основная функция взаимодействия с пользователем через консоль.
    """
    print("=== ПОИСК ВАКАНСИЙ С HH.RU ===")

    # --- запросы пользователя ---
    query = input("Введите поисковый запрос: ").strip()
    top_n = int(input("Введите количество вакансий для топ-N: ").strip())
    keywords = input("Введите ключевые слова (через пробел): ").lower().split()

    salary_input = input("Введите диапазон зарплат (например: 50000-150000): ").replace(" ", "")
    try:
        min_salary, max_salary = map(int, salary_input.split("-"))
    except Exception:
        print("Неверный формат диапазона зарплат. Использую 0 - 10 000 000.")
        min_salary, max_salary = 0, 10_000_000

    # --- получение вакансий ---
    hh = HeadHunterAPI()
    raw_vacancies = hh.get_vacancies(query)
    vacancies = Vacancy.cast_to_object_list(raw_vacancies)

    # --- сохранение в файл ---
    storage = JSONSaver()
    for v in vacancies:
        storage.add_vacancy(v)

    print(f"Получено вакансий: {len(vacancies)}. Сохранено в файл.")

    # --- фильтрация ---
    vacancies = filter_by_keywords(vacancies, keywords)
    vacancies = filter_by_salary_range(vacancies, min_salary, max_salary)

    # --- сортировка и топ ---
    vacancies = sort_vacancies(vacancies)
    top_v = get_top_n(vacancies, top_n)

    # --- вывод ---
    print("\n=== ТОП ВАКАНСИЙ ===")
    for v in top_v:
        print(
            f"\nНазвание: {v.title}\n"
            f"Зарплата: {v.salary}\n"
            f"Ссылка: {v.url}\n"
            f"Описание: {v.description[:200]}..."
        )


if __name__ == "__main__":
    user_interaction()
