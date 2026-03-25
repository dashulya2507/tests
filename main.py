# main.py


def sorted_courses(courses):
    durations_dict = {}
    for id, course in enumerate(courses):
        key = course["duration"]
        if key in durations_dict:
            durations_dict[key].append(id)
        else:
            durations_dict[key] = [id]
    durations_dict = dict(sorted(durations_dict.items()))
    result = []
    for duration, ids in durations_dict.items():
        for id in ids:
            result.append(f'{courses[id]["title"]} - {duration} месяцев')
    return result



def solve(todo_list: list, workday: float = 8):
    worktime = sum(task[1] for task in todo_list)
    return workday - worktime



def reverse(string: str) -> str:
    return string[::-1].lower()



courses_list = [
    {"title": "Java-разработчик с нуля", "duration": 14},
    {"title": "Fullstack-разработчик на Python", "duration": 20},
    {"title": "Python-разработчик с нуля", "duration": 12},
    {"title": "Frontend-разработчик с нуля", "duration": 20}
]

todo_list_example = [
    ["Разобрать почту", 1],
    ["Обзвонить клиентов", 2],
    ["Запланировать дела на завтра", 0.6],
    ["Сделать презентацию", 3],
    ["Созвон с командой", 0.5]
]