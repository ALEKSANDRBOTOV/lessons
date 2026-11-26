
OPERATIONS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b if b != 0 else "Ошибка: на ноль делить нельзя!"
}

def calculate(a, b, op):
    """Проверка команды и вычисление"""
    if op not in OPERATIONS:
        return "Ошибка! Неизвестная операция"
    return OPERATIONS[op](a, b)

def get_number(text, memory):
    """Для работы с предыдущим результатом""" 
    if text == "п":
        if memory is None:
            raise ValueError("Память пока пуста!")
        return memory
    return float(text)

print("Калькулятор ('выход' — завершить, 'п' — число из памяти)")
memory = None

while True:
    print(f"\n[В памяти: {memory}]" if memory is not None else "\n[Память пуста]")

    a = input("Первое число: ").strip().lower()
    b = input("Второе число: ").strip().lower()
    op = input("Действие (+, -, *, /): ").strip()

    if a == "выход" or b=="выход" or op.lower()=="выход":
        break

    try:
        num1 = get_number(a, memory)
        num2 = get_number(b, memory)
        result = calculate(num1, num2, op)
        print(f"Результат: {result}")

        if isinstance(result, (int, float)):
            memory = result

    except ValueError as err:
        # Выведет либо наше сообщение ("Память пока пуста!"), либо ошибку перевода в число
        print(f"Ошибка: {err}")