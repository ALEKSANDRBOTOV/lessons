import json

DEFAULTS = {"theme": "light", "lang": "ru", "notifications": True}


def load_settings(text):
    """Разбирает настройки из JSON и дополняет их значениями по умолчанию."""
    result = DEFAULTS.copy()

    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return result

    # Проверяем, что распарсенный JSON является именно словарем (объектом)
    if not isinstance(data, dict):
        return result

    # Обновляем только те ключи, которые есть в DEFAULTS
    for key in DEFAULTS:
        if key in data:
            result[key] = data[key]

    return result

# Пример использования:
# load_settings('{"theme": "dark"}')  # {"theme": "dark", "lang": "ru", "notifications": True}



def count_errors(path):
    """Считает строки уровня ERROR в лог-файле."""
    error_count=0
    with open(path, encoding="utf-8") as f:
        for line in f:
            if ":" not in line:
                continue
            level, _ = line.split(":", 1)
            if level.strip() == "ERROR":
                error_count += 1
    return error_count



import csv
import io


def total_revenue(csv_text):
    """Считает выручку по CSV-выгрузке заказов."""
    total=0.0
    f = io.StringIO(csv_text)
    reader = csv.DictReader(f)

    for row in reader:
        # Пропускаем пустые строки или строки без нужных данных
        if not row or not row.get("price") or not row.get("quantity"):
            continue

        price = float(row["price"])
        quantity = int(row["quantity"])
        total += price * quantity

    return round(total, 2)


# Пример использования:
# total_revenue("product,price,quantity\nРучка,10,2\n")  # 20.0
            


# Пример использования:
# count_errors("night.log")  # 2




import csv


def save_scores(path, scores):
    """Записывает рейтинг участников в CSV-файл."""
    sorted_scores = sorted(scores.items(), key=lambda item: (-item[1], item[0]))

    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "score"])
        for name, score in sorted_scores:
            writer.writerow([name, score])

    return len(scores)


# Пример использования:
# save_scores("rating.csv", {"Аня": 90, "Вика": 98})  # 2