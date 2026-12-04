
grades=[int(i) for i in input().split()]
grades.sort(reverse=True)
top=", ".join(map(str, grades[:3]))
print (f"Лидеры: {top}") # Печатает топ3



queue = input().split(", ")
name = input().strip().lower()

if name.capitalize() in queue:
    print (f"Место в очереди: {queue.index(name.capitalize())+1}")
    if queue.index(name.capitalize())==0:
        print("Впереди никого")
    else:
        print (f"Впереди: {queue[(queue.index(name.capitalize()))-1]}")
else:
    print ("В очереди нет такого имени") # Ищет имя в массиве, сообщает место и человека перед ним



password = input()

is_long=8
int_count= sum(1 for i in password if i.isdigit())
word_count= any(i.isalpha() for i in password)
check="Слабый"
if len(password)>=is_long and int_count>0 and word_count:
    check="Надёжный"
print (f"Длина: {len(password)}")
print (f"Цифр: {int_count}")
print(check) # Сообщает данные о пароле



code = input()

if len(code.strip().upper())==8 and code.strip().upper()[0]=="K" and code.strip().upper()[1]=="D" and code.strip().upper()[-4:].isdigit():
    print(f"Принят: {code.strip().upper()}")
else:
    print ("Не принят") # Проверяет заказ на формат



limit = int(input())
title = input()

if len(title.strip())>limit:
    if title.strip()[:limit-3].endswith(" "):
        print (f"{title.strip()[:limit-4]}...")
    else:
        print (f"{title.strip()[:limit-3]}...")
else:
    print (title.strip()) # Печатает разрашённое количество текста и при надобности обрезает и дополняет многоточием



balance = int(input())

while balance > 0:
    command = input()
    if command == "стоп":
        break
    
    amount = int(command)
    if amount <= balance:
        balance -= amount
        print(f"Выдано {amount} руб.")
    else:
        print("Недостаточно средств")

print(f"Остаток: {balance} руб.") # Выводит сообщение об операциях о выдаче наличных  и останавливается по слову СТОП



plan=int(input())
days=int(input())
badd=0
bestd=0
count=1
total=0
for index,_ in enumerate(range(days)):
    plus=int(input())
    if plus<plan:
        badd+=1
    if bestd<plus:
        bestd=plus
        count=index+1
    total+=plus
print (f"Выручка: {total} руб.")
print (f"Лучший день: {count}")
print (f"Дней ниже плана: {badd}") # Считает и печатает общую выручку, находит лучший день и количество дней ниже плана



pin = input()

n=3
while n>=1:
    new_pin=input()
    if new_pin==pin:
        print("Доступ открыт")
        break
    elif n-1==0:
        print("Карта заблокирована")        
        break
    else:
        n-=1
        print(f"Неверно. Осталось попыток: {n}") # Три попытки ввода ПИН-КОДА



count = 0
total = 0

mid=0
while True:
    mes=input()
    if mes=="стоп":
        break
    price=float(mes)
    count+=1
    total+=price
if count==0:
    print ("Чеков нет")
else:
    mid=total/count
    print (f"Чеков: {count}")
    print (f"Выручка: {total:.2f} руб.")
    print (f"Средний чек: {mid:.2f} руб.") # Средний чек смены



price = int(input())
deposit = int(input())
bonus = int(input())

month_count=0
box=0
while box<price:
    box+=deposit
    deposit+=bonus
    month_count+=1
print (f"Месяцев: {month_count}")
print (f"Накоплено: {box} руб.") # Посчитает сколько месяцев нужно копить и сколько накопится.


menu = {"эспрессо": 150, "капучино": 220, "латте": 250, "чай": 120, "круассан": 180}
order = input().split()
answer=0
no=[]

for ch in order:
    if ch.lower() in menu:
        answer+=menu[ch.lower()]
    else:
        no.append(ch.lower())
print (f"Итого: {answer} руб.")
if no:
    print (f"Нет в меню: {', '.join(no)}") # Посчитает сумму заказа и соберёт названия, которых нет в меню.



count = int(input())

sklad={}
answer=[]
for _ in range(count):
    name, count= input().split()
    sklad[name] = sklad.get(name, 0) + int(count)
for name, total in sklad.items():
    print (f"{name}: {total}")
    if total==0:
        answer.append(name)
if answer:
    print (f"Закончилось: {', '.join(answer)}") # Сводит записи в остатки по товарам и выводит итог.




do=input().lower().split()
answer={}
for part in do:
    if part.startswith("#") and len(part)>1 and part.startswith("#") not in answer:
        answer[part] = answer.get(part, 0)+1
    elif part.startswith("#") and len(part)>1:
        answer[part]+=1
if len(answer)==0:
    print ("Хэштегов нет")
else:
    for name, total in answer.items():
        print (f"{name}: {total}")
    print (f"Разных хэштегов: {len(answer)}") # Читает текст поста и запоминает все хэштеги со словами



raw_names = input().split(",")
guests = [name.strip().title() for name in raw_names if name.strip()]

guests.sort()

print(f"Гостей: {len(guests)}")
if guests:
    print(", ".join(guests)) # Читает строку с именами и печатает число гостей и список по алфавиту.



def taxi_fare(distance, wait_minutes, is_night):
    return 150+((distance-3)if distance>3 else 0)*25+wait_minutes*8+(100 if is_night else 0) # Цена поездки на такси

# Пример использования:
# taxi_fare(5, 0, False)  # 200
# taxi_fare(3, 0, False)  # 150



def is_valid_nick(nick):
    """Проверка на корректность ника по длине и первому символу"""
    if not (3 <= len(nick) <= 16):
        return False
    if not nick[0].isalpha():
        return False
    return all(ch.isalnum() or ch == "_" for ch in nick)



def grade_stats(grades):
    # Собери словарь со сводкой и верни его через return.
    if len(grades)==0:
        return {"count": 0, "best": 0, "worst": 0, "passed": 0}
    answer={"count": len(grades), "best": max(grades), "worst": min(grades), "passed": sum(1 for g in grades if g>=3)}
    return answer



def line_total(line):
    # Сумма одной позиции корзины.
    return line["price"] * line["qty"]


def cart_total(lines):
    # Сумма всех позиций корзины.
    return sum(line_total(line) for line in lines)



def delivery_fee(total):
    # Стоимость доставки по сумме корзины.
    if total == 0 or total >= 3000:
        return 0
    return 300


def to_pay(lines):
    # Сумма к оплате вместе с доставкой.
    total = cart_total(lines)
    return total + delivery_fee(total)


# Пример использования:
# to_pay([{"price": 450, "qty": 2}, {"price": 1200, "qty": 1}])  # 2400




def parse_record(text):
    # Разбери запись вида «бег 30» на название и минуты.
    name, count=text.lower().split()
    return [name, int(count)]


def minutes_by_activity(texts):
    # Сложи минуты по видам тренировок.
    answer={}
    for item in texts:
        name, minutes = parse_record(item)
        answer[name] = answer.get(name, 0) + minutes
    return answer


def report_lines(texts):
    # Собери строки отчёта по видам тренировок.
    total = minutes_by_activity(texts)
    return [f"{name}: {total[name]} мин" for name in sorted(total)]
    

# Пример использования:
# parse_record("бег 30")                  # ["бег", 30]
# report_lines(["йога 45", "бег 30"])     # ["бег: 30 мин", "йога: 45 мин"]



def overage(used,included,price):
    """Возвращает дополнительную стоимость за потраченное сверх тарифа"""
    dop=0
    if used>included:
        dop=(used-included)*price
    return dop

def monthly_bill(minutes,gigabytes,plan):
    """Возвращает итоговую сумму за месяц"""
    dop_fee_m=0
    dop_fee_g=0
    if plan["minutes"]<minutes:
        dop_fee_m=overage(minutes,plan["minutes"],plan["minute_price"])
    if plan["gb"]<gigabytes:
        dop_fee_g=overage(gigabytes,plan["gb"],plan["gb_price"])
    return plan["fee"]+dop_fee_m+dop_fee_g



def late_count(deliveries, limit):
    """Возвращает количесвто поездок превысивших лимит по времени"""
    return sum(1 for d in deliveries if d["minutes"] > limit)

def by_courier(deliveries):
    """Возвращает словарь - курьер : поездок"""
    counts = {}
    for d in deliveries:
        name = d["courier"]
        counts[name] = counts.get(name, 0) + 1
    return counts

def busiest(deliveries):
    """возвращает курьера с наибольшим количество поездок"""
    counts = by_courier(deliveries)
    if not counts:
        return ""
    return max(counts, key=counts.get)



def line_total(price, quantity):
    """Умножает цену на количество"""
    return price * quantity


def receipt_total(lines):
    """Возвращает общую сумму"""
    total = 0
    for line in lines:
        total += line_total(line["price"], line["qty"])
    return total


def receipt_text(lines):
    """Возвращает Итого"""
    return f"Итого: {receipt_total(lines)} руб."



def present_days(marks):
    """Счётчик посещений"""
    count = 0
    for index,_ in enumerate(marks, start=0):
        w=marks[index]
        if w == "был":
            count += 1
    return count


def attendance_percent(marks):
    """Средний бал"""
    return (present_days(marks) * 100 // len(marks)) if len(marks)>0 else 0


def student_report(journal, name):
    """Наличие в жрнале и средний бал"""
    if name not in journal:
        return f"{name}: нет в журнале"
    else:
        marks = journal[name]
    return f"{name}: {attendance_percent(marks)}%"



def parse_price(text):
    """ Возвращает цену дробным числом или None, если текст не цена"""
    try:
        price=float(text.replace(",","."))
    except ValueError:
        return None

    if price<=0:
        return None
    return price



def sum_valid(texts):
    # Сложи целые числа из списка и посчитай пропущенные строки.
    total=0
    skipped=0
    for i in texts:
        try:
            total+=int(i)
        except ValueError:
            skipped+=1
    return {"total": total, "skipped": skipped}


# Пример использования:
# sum_valid(["100", "возврат", "250"])  # {"total": 350, "skipped": 1}



def parse_order(text):
    # Верни словарь заказа или подними ValueError с текстом из правил.
    parts=text.split()
    if len(parts)!=2:
        raise ValueError("нужно два слова: товар и количество")

    item,qty_str=parts
    try:
        qty=int(qty_str)
    except:
        raise ValueError ("количество должно быть целым числом")

    if qty<1:
        raise ValueError ("количество должно быть не меньше 1")

    return {"item": item.lower(), "qty": qty}


# Пример использования:
# parse_order("кофе 2")  # {"item": "кофе", "qty": 2}
# parse_order("кофе")    # ValueError: нужно два слова: товар и количество



# Напиши функцию import_grades(lines).
def import_grades(lines):
    """Возвращает словарь с принятыми оценкаим и ошибками"""
    grades = {}
    errors = []

    for ind, line in enumerate(lines, start=1):
        parts = line.split(";")
        if len(parts) != 2:
            errors.append(f"строка {ind}: нужны фамилия и оценка")
            continue

        name = parts[0].strip()
        grade_s = parts[1].strip()

        if not name:
            errors.append(f"строка {ind}: нужны фамилия и оценка")
            continue

        try:
            grade = int(grade_s)
        except ValueError:
            errors.append(f"строка {ind}: оценка не число")
            continue

        if not (2 <= grade <= 5):
            errors.append(f"строка {ind}: оценка вне диапазона")
            continue

        grades[name] = grade

    return {"grades": grades, "errors": errors}



# Напиши функцию calculate(text).
OPERATIONS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": lambda a, b: a / b,
}


def calculate(text):
    """Калькулятор"""
    parts = text.split()
    if len(parts) != 3:
        raise ValueError("нужно: число, знак, число")

    a_str, op, b_str = parts

    try:
        a = int(a_str)
        b = int(b_str)
    except ValueError:
        raise ValueError("не число")

    if op not in OPERATIONS:
        raise ValueError("неизвестный знак")

    if op == "/" and b == 0:
        raise ValueError("деление на ноль")

    return OPERATIONS[op](a, b)



def add_task(tasks, text):
    text = text.strip()
    if text == "":
        return "Пустое дело добавить нельзя"
    tasks.append(text)
    return f"Добавлено: {text}"


def list_lines(tasks):
    if len(tasks) == 0:
        return ["Список пуст"]
    lines = []
    number = 1
    for task in tasks:
        lines.append(f"{number}. {task}")
        number += 1
    return lines


tasks = []
while True:
    print("Команда?")
    command = input()
    if command == "выход":
        print("Пока!")
        break
    elif command == "добавить":
        print("Что сделать?")
        print(add_task(tasks,input()))
    elif command == "список":
        for line in list_lines(tasks):
            print(line)
    else:
        print(f"Неизвестная команда: {command}")

    

# Трекер привычек, этап 1.
# Начни со скелета: цикл, который читает команду и умеет только выходить.
# Потом добавляй по одной команде и запускай после каждой.
n=0
while True:
    command=input()

    if command=="отметить":
        what=input()
        n+=1
        print (f"Отмечено: {what}")       
    elif command=="выход":
        print (f"Отметок за сеанс: {n}\nПока!")
        break
    else:
        print("Неизвестная команда")