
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
print (f"Накоплено: {box} руб.") # Посчитаtn сколько месяцев нужно копить и сколько накопится.

