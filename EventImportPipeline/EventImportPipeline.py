
def validate_record_line(line):
    """фейс-контроль строки: два «;», дата из 10 символов с дефисами, сумма непуста."""
    if line.count(";") != 2:
        return False
    parts = line.split(";")
    if len(parts[0]) != 10:
        return False
    if parts[0][4] != "-" or parts[0][7] != "-":
        return False
    return parts[1] != ""


def split_record_line(line):
    """резка строки выгрузки: словарь сырых полей date/amount_raw/note_raw."""
    parts = line.split(";")
    return {"date": parts[0], "amount_raw": parts[1], "note_raw": parts[2]}


def parse_amount_field(amount_raw):
    """конвертер суммы: строка рублей («890.50» или «420») в int копеек."""
    dot = amount_raw.find(".")
    if dot == -1:
        return int(amount_raw) * 100
    rubles = int(amount_raw[:dot])
    kopecks = int(amount_raw[dot + 1 :])
    return rubles * 100 + kopecks


def normalize_note(note_raw):
    """чистка заметки: табы в пробелы, strip краёв, схлопывание пробелов."""
    cleaned = note_raw.replace("\t", " ").strip()
    words = cleaned.split()
    return " ".join(words)


def build_expense_record(line):
    """сборщик записи: валидная строка выгрузки в {date, amount, note}."""
    parts = split_record_line(line)
    return {
        "date": parts["date"],
        "amount": parse_amount_field(parts["amount_raw"]),
        "note": normalize_note(parts["note_raw"]),
    }


def match_keyword(note, keyword):
    """поиск ключа: keyword как подстрока заметки без учёта регистра."""
    return keyword in note.lower()


def pick_category(note, rules):
    """выбор категории: категория первого сработавшего правила, иначе «прочее»."""
    for rule in rules:
        if match_keyword(note, rule[0]):
            return rule[1]
    return "прочее"


def categorize_record(record, rules):
    """категоризация: копия записи с категорией заметки под ключом category."""
    result = dict(record)
    result["category"] = pick_category(record["note"], rules)
    return result


def apply_rules_to_import(lines: list[str], rules: list[tuple[str, str]]) -> list[dict]:
    """Полный конвейер импорта «Копилки»: строки выгрузки в категоризированные записи."""
    answer=[]
    for line in lines:
        if validate_record_line(line):
            record=build_expense_record(line)
            categorized=categorize_record(record, rules)
            answer.append(categorized)
    return answer


# Пример использования:
# records = apply_rules_to_import(
#     ["2026-05-05;1250.00;Кофе с коллегами"],
#     [("кофе", "еда вне дома")],
# )
# print(records)  # [{'date': '2026-05-05', 'amount': 125000, 'note': 'Кофе с коллегами', 'category': 'еда вне дома'}]
