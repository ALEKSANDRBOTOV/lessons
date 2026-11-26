
def greet_user(name):
    """Собирает строку приветствия по имени пользователя."""
    if name.strip()=="":
        return "Привет, гость!"
    return f"Привет, {name.strip().lower().title()}!"


# Пример использования:
# greet_user("Аня")  # "Привет, Аня!"

def is_adult(age):
    """Сообщает, достиг ли возраст совершеннолетия."""
    if age<18:
        return False
    return True


# Пример использования:
# is_adult(18)  # True

def final_price(price, discount_percent):
    """Считает цену товара с учётом процента скидки."""
    return round(price-price/100*discount_percent,2)


# Пример использования:
# final_price(1000, 20)  # 800.0

def absolute_diff(a, b):
    """Возвращает разницу между a и b без знака (всегда >= 0). Без abs"""
    return a-b if a-b>=0 else (a-b)*-1


# Пример использования:
# absolute_diff(10, 3)  # 7

def clamp(value, low, high):
    """Прижимает value к ближайшей границе диапазона [low, high]."""
    return low if value<low else high if value>high else value



# Пример использования:
# clamp(42, 0, 10)  # 10