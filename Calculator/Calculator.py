
OPERATIONS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b if b != 0 else "Ошибка: на ноль делить нельзя!"
}

def calculate(a,b, op):
    if op not in OPERATIONS:
        return "Ошибка! Неизвестная операция"
    return OPERATIONS[op](a,b)

print ("Простой калькулятор ('выход' - завершить)")

while True:
    print ("Введите первое число")
    a=float(input())
    print ("Введите второе число")
    b=float(input())
    print ("Введите знак действия")
    op=input()

    try: # если ввели неправильно
        result = calculate(float(first), float(second), op)
        print(f"Результат: {result}")
    except ValueError:
        print("Ошибка: нужно вводить числа!")
