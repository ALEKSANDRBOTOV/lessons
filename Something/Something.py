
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
