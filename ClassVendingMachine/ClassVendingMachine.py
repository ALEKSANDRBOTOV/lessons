
class VendingMachine:
    """Автомат напитков: вставленные копейки и счётчик продаж.

    Заведите в __init__ два атрибута с нулями. Реализуйте
    insert(kopecks) — копит вставленную сумму между вызовами;
    buy(price_kopecks) — если вставлено не меньше цены, списывает
    ровно цену, увеличивает продажи на один и возвращает True,
    иначе False и НИЧЕГО не меняется (fail-closed); change() —
    возвращает невостребованный остаток и обнуляет его, повторный
    вызов даст 0; sold_count() — продано за всё время, выдача
    сдачи на счётчик не влияет. Покупка ровно на остаток легальна.
    """

    def __init__(self):
        self.kopecks=0
        self.solded=0

    def insert(self,x):
        self.kopecks+=x

    def buy(self, price):
        if self.kopecks>=price:
            self.kopecks-=price
            self.solded+=1
            return True
        return False

    def change(self):
        try:
            return self.kopecks
        finally:
            self.kopecks=0

    def sold_count(self):
        return self.solded


# Пример использования:
# machine = VendingMachine()
# machine.insert(10000)
# print(machine.buy(7500))  # True
# print(machine.change())  # 2500
# print(machine.change())  # 0
# print(machine.sold_count())  # 1
