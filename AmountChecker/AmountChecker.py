
def parse_amount(text):
    try:
        value = int(text)
    except ValueError:
        return None
    if value <= 0:
        return None
    return value


def summary_lines(expenses):
    total = sum(expenses.values())
    if not expenses:
        return [f"Итого: {total}"]

    lines = [f"Итого: {total}"]
    for category, amount in expenses.items():
        lines.append(f"{category}: {amount}")

    top_category = max(expenses, key=expenses.get)
    lines.append(f"Больше всего: {top_category}")
    return lines


expenses = {}
limit = None

while True:
    command = input()
    if command == "выход":
        print("Пока!")
        break
    elif command == "расход":
        category = input().strip().lower()
        amount = parse_amount(input())

        if not category:
            print("Ошибка: категория")
        elif amount is None:
            print("Ошибка: сумма")
        else:
            expenses[category] = expenses.get(category, 0) + amount
            print(f"Записано: {category} {amount}")
            total = sum(expenses.values())
            if limit is not None and total > limit:
                print(f"Внимание: лимит превышен на {total - limit}")
    elif command == "лимит":
        new_limit = parse_amount(input())
        if new_limit is not None:
            limit = new_limit
            print(f"Лимит: {limit}")
        else:
            print("Ошибка: сумма")
    elif command == "сводка":
        for line in summary_lines(expenses):
            print(line)
    else:
        print("Ошибка: команда")
