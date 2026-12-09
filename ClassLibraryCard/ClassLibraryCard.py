
class LibraryCard:
    """Читательский билет: имя читателя и до трёх книг на руках.

    Сохраните reader в __init__ и заведите пустой список книг.
    Реализуйте borrow(title) — False без изменений, если книга уже
    на руках (эта проверка первая) или на руках уже три книги;
    иначе добавить в конец и True. give_back(title) — False, если
    книги нет на руках, иначе удалить её и True. titles() — КОПИЯ
    списка книг в порядке взятия: изменение результата не должно
    менять билет. Неудачная операция не меняет ничего.
    """

    def __init__(self, reader):
        self.reader=reader
        self.books=[]

    def borrow(self, title):
        if title in self.books or len(self.books)==3:
            return False
        self.books.append(title)
        return True

    def give_back(self, title):
        if title not in self.books:
            return False
        self.books.remove(title)
        return True

    def titles(self):
        return self.books.copy()


# Пример использования:
# card = LibraryCard("Лена Хмель")
# print(card.borrow("Дюна"))  # True
# print(card.borrow("Солярис"))  # True
# print(card.borrow("Дюна"))  # False
# print(card.titles())  # ['Дюна', 'Солярис']
