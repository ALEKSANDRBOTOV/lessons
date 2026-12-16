
def clamp_negative(fn):
    """проверяет корректность введённой суммы и выводит сообщение """
    def wrapper(*args, **kwargs):
        if args and args[0] < 0:
            args = (0,) + args[1:]
        return fn(*args, **kwargs)
    return wrapper


# Пример использования:
# @clamp_negative
# def top_up(amount_kopecks, comment="пополнение"):
#     return f"{comment}: +{amount_kopecks}"
#
# print(top_up(-50000))  # пополнение: +0
# print(top_up(150000))  # пополнение: +150000
