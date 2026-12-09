
class WaterBottle:
    """Умная бутылка: объём capacity_ml, уровень стартует полным.

    Сохраните capacity_ml в __init__ и заведите атрибут уровня,
    равный объёму, — бутылку продают полной. Реализуйте drink(ml) —
    уровень минус ml, но не ниже нуля: если глоток больше остатка,
    уровень становится ровно 0; refill() — уровень снова равен
    capacity_ml; level() — текущий уровень в миллилитрах. level()
    состояние не меняет, drink(0) легален.
    """

    def __init__(self, capacity_ml):
        self.capacity_ml=capacity_ml
        self.maxim=self.capacity_ml

    def drink(self, out):
        if out>self.capacity_ml:
            self.capacity_ml=0
        else:
            self.capacity_ml-=out
        return self.capacity_ml

    def level(self):
        return self.capacity_ml

    def refill(self):
        self.capacity_ml=self.maxim
        return self.capacity_ml



# Пример использования:
# bottle = WaterBottle(750)
# bottle.drink(200)
# print(bottle.level())  # 550
# bottle.drink(9999)
# print(bottle.level())  # 0
# bottle.refill()
# print(bottle.level())  # 750
