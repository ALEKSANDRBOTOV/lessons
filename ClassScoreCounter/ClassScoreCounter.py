
class ScoreCounter:
    """Табло партии: сумма очков и лучшее одиночное начисление.

    Заведите в __init__ два атрибута с нулями. Реализуйте
    add(points) — прибавляет points к сумме и обновляет лучшее
    начисление при строгом превышении (points >= 0 гарантировано);
    total() — сумма всех начислений; best() — максимальное
    одиночное начисление, 0 без начислений. Лучшее — про один ход:
    после add(30) и add(45) это 45, а не 75.
    """

    def __init__(self):
        self._total=0
        self._best=0

    def add(self, x):
        self._total+=x
        if x>self._best:
            self._best=x

    def total(self):
        return self._total

    def best(self):
        return self._best

# Пример использования:
# counter = ScoreCounter()
# counter.add(30)
# counter.add(45)
# counter.add(10)
# print(counter.total())  # 85
# print(counter.best())  # 45
