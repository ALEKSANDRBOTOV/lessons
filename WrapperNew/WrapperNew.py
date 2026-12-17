
def memoize_last(fn):
    """Декоратор: кэш результата последнего вызова (глубина 1).

    Верните обёртку: если позиционные аргументы совпадают с
    аргументами предыдущего вызова — верните закэшированный
    результат, не вызывая fn. Иначе вызовите fn, запомните
    аргументы и результат в атрибутах обёртки и верните результат.
    Кэш хранит ровно один вызов: новые аргументы замещают старые.
    До первого вызова кэш пуст — первый вызов всегда честный.
    """
    has_cache = False
    last_args = None
    last_result = None

    def wrapper(*args, **kwargs):
        nonlocal has_cache, last_args, last_result
        if has_cache and args == last_args:
            return last_result
        last_result = fn(*args, **kwargs)
        last_args = args
        has_cache = True
        return last_result

    return wrapper


# Пример использования:
# @memoize_last
# def fetch_forecast(city, day):
#     return f"{city}, день {day}: +21"
#
# fetch_forecast("Казань", 1)  # честный вызов
# fetch_forecast("Казань", 1)  # из кэша, fetch не вызвана
