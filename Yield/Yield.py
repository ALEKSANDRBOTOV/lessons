
def launch_countdown(start: int):
    """Генератор обратного отсчёта для стартового табло картинг-трассы."""
    while start >= 1:
        yield start
        start -= 1
    yield "Старт!"


# Пример использования:
# signals = list(launch_countdown(3))
# print(signals)  # [3, 2, 1, 'Старт!']


def paginate_feed(items: list, per_page: int):
    """Режет ленту объявлений барахолки на страницы по требованию."""
    for i in range(0, len(items), per_page):
        yield items[i : i + per_page]


# Пример использования:
# pages = list(paginate_feed(["Лыжи детские", "Самокат", "Гитара", "Палатка", "Велокресло"], 2))
# print(pages)  # [['Лыжи детские', 'Самокат'], ['Гитара', 'Палатка'], ['Велокресло']]



def running_balance(operations: list):
    """Считает баланс карты после каждой операции выписки."""
    answer=0
    for o in operations:
        answer+=o
        yield answer


# Пример использования:
# statement = list(running_balance([10000, -3000, 500]))
# print(statement)  # [10000, 7000, 7500]



def lazy_event_filter(events: list, kind: str):
    """Лениво отбирает события умного офиса нужного вида."""
    for event in events:
        if event["kind"]==kind:
            yield event


# Пример использования:
# events = [{"kind": "motion", "place": "переговорка"}, {"kind": "door", "place": "серверная"}]
# alerts = lazy_event_filter(events, "door")
# print(next(alerts))  # {'kind': 'door', 'place': 'серверная'}



def take_until_budget(amounts, limit: int):
    """Пропускает расходы поездки, пока они влезают в бюджет."""
    check=0
    for amount in amounts:
        if (check+amount)<=limit:
            check+=amount
            yield amount
        else:
            break



# Пример использования:
# spendings = list(take_until_budget([40000, 35000, 30000], 80000))
# print(spendings)  # [40000, 35000]
