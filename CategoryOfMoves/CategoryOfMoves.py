
def match_keyword(note, keyword):
    """Готовый поиск ключа: keyword как подстрока заметки без учёта регистра."""
    return keyword in note.lower()


def pick_category(note, rules):
    """Готовый выбор категории: категория первого сработавшего правила, иначе «прочее»."""
    for rule in rules:
        if match_keyword(note, rule[0]):
            return rule[1]
    return "прочее"


def categorize_record(record, rules):
    """Дописывает категорию в копию записи расхода.

    Начните с копии dict(record), выберите категорию готовым
    pick_category по полю "note" и положите её в копию под ключом
    "category". Исходный record после вызова обязан остаться ровно
    таким же, каким пришёл.
    """
    result=record.copy()
    result["category"]=pick_category(result["note"], rules)
    return result


# Пример использования:
# record = {"date": "2026-05-05", "amount": 125000, "note": "Кофе с коллегами"}
# categorized = categorize_record(record, [("кофе", "еда вне дома")])
# print(categorized)  # {'date': '2026-05-05', 'amount': 125000, 'note': 'Кофе с коллегами', 'category': 'еда вне дома'}
