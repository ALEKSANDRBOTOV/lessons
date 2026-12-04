
def report_lines(stats):
    if len(stats) == 0:
        return ["Отметок нет"]
    lines = []
    for habit in stats:
        lines.append(f"{habit}: {stats[habit]}")
    return lines


def parse_goal(text):
    # Верни целое число больше нуля или None, если текст не подходит.
    try:
        value = int(text)
    except ValueError:
        return None
    if value <= 0:
        return None
    return value


goal = None
count = 0
stats = {}

while True:
    command = input()
    if command == "выход":
        print(f"Отметок за сеанс: {count}")
        print("Пока!")
        break
    elif command == "отметить":
        habit = input().strip().lower()
        if habit == "":
            print("Ошибка: пустое название")
        else:
            count += 1
            stats[habit] = stats.get(habit, 0) + 1
            print(f"Отмечено: {habit}")
            if goal is not None and count >= goal:
                print("Цель выполнена")
    elif command == "отчёт":
        for line in report_lines(stats):
            print(line)
    elif command == "цель":
        new_goal = parse_goal(input())
        if new_goal is not None:
            goal = new_goal
            print(f"Цель: {goal}")
        else:
            print("Ошибка: неверная цель")
    else:
        print("Неизвестная команда")
