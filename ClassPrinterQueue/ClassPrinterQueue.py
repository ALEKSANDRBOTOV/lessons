
class PrintQueue:
    """Очередь печати офисного принтера: документы строго по порядку.

    Заведите в __init__ пустой список. Реализуйте enqueue(doc) —
    ставит документ в конец очереди; take_next() — забирает и
    возвращает ПЕРВЫЙ добавленный документ (FIFO), а из пустой
    очереди возвращает None, не падая; size() — сколько документов
    ждёт печати. Повторная отправка того же имени легальна —
    документ напечатается дважды.
    """

    def __init__(self):
        self.lis=[]

    def enqueue(self, doc):
        self.lis.append(doc)

    def take_next(self):
        if not self.lis:
            return None
        return self.lis.pop(0)

    def size(self):
        return len(self.lis)


# Пример использования:
# queue = PrintQueue()
# queue.enqueue("Отчёт за май")
# queue.enqueue("Договор аренды")
# queue.enqueue("Накладная 114")
# print(queue.take_next())  # Отчёт за май
# print(queue.size())  # 2
