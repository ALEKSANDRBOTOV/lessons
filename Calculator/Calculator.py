
OPERATIONS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b if b != 0 else "Ошибка: на ноль делить нельзя!"
}

def calculate(a,b, op):
    """Проверяет корректность ввода символа и возвращает результат действия"""
    if op not in OPERATIONS:
        return "Ошибка! Неизвестная операция"
    return OPERATIONS[op](a,b)

print ("Простой калькулятор ('выход' - завершить)")

while True:
    print ("Введите первое число")
    a=input()
    if a.strip().lower()=="выход":
        break
    print ("Введите второе число")
    b=input()
    print ("Введите знак действия")
    op=input()


    try: # если ввели неправильно
        result = calculate(float(a), float(b), op)
        print(f"Результат: {result}")
    except ValueError:
        print("Ошибка: нужно вводить числа!")
