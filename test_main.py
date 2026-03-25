# test_main.py
import pytest
from main import sorted_courses, courses_list, solve, reverse

# Тест 1: сортировка курсов
@pytest.mark.parametrize("input_courses, expected_output", [
    (courses_list, [
        "Python-разработчик с нуля - 12 месяцев",
        "Java-разработчик с нуля - 14 месяцев",
        "Fullstack-разработчик на Python - 20 месяцев",
        "Frontend-разработчик с нуля - 20 месяцев"
    ])
])
def test_sorted_courses(input_courses, expected_output):
    assert sorted_courses(input_courses) == expected_output


# Тест 2: todo_list
@pytest.mark.parametrize("todo_list, workday, expected", [
    ([["Разобрать почту", 1],
      ["Обзвонить клиентов", 2],
      ["Запланировать дела на завтра", 0.6],
      ["Сделать презентацию", 3],
      ["Созвон с командой", 0.5]], 8, 0.9),
    ([["Задача1", 2], ["Задача2", 3]], 10, 5),
    ([["Тест", 1]], 8, 7)
])
def test_solve(todo_list, workday, expected):
    result = round(solve(todo_list, workday), 1)
    assert result == expected


# Тест 3: реверс строки
@pytest.mark.parametrize("input_str, expected", [
    ("QwertY", "ytrewq"),
    ("!dlroW olleH", "hello world!"),
    ("хаЗерс хишав ХИТЭ в ясларбозар от-ценокан Я", "я наконец-то разобрался в этих ваших срезах")
])
def test_reverse(input_str, expected):
    assert reverse(input_str) == expected