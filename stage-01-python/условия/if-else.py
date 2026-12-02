# LESSON >> https://stepik.org/lesson/761539/step/1?unit=763661
# ---------------------------------------------------------
age = int(input("Введите возраст посетителя: "))

# if age >= 18:
#     price_ticket = 20
# else:
#     price_ticket = 8

price_ticket = 20 if age >= 18 else 8

print(f"Цена билета составит {price_ticket} тугриков")

# ---------------------------------------------------------
number = int(input("Введите число: "))

result = 'chet' if number % 2 == 0 else 'ne chet'
print(result)


# --------------------------------------------------------- REVERSE in if-else

score = int(input("Введите количество баллов: "))
city = input("Введите город: ")
# Слишком сложная запись
# result = 'Подходит' if age > 18 and score > 80 and city == 'Москва' else 'Не подходит'


if age > 18 and score > 80 and city == 'Москва':
    result = 'Подходит'
else:
    result = 'Не подходит'

print(result)

# --------------------------------------------------------- ELIF
#   https://stepik.org/lesson/295935/step/1?unit=277639

day = int(input("Введите день недели (1-7): "))

if day == 1:
    print("Понедельник")
elif day == 2:
    print("Вторник")
elif day == 3:
    print("Среда")
elif day == 4:
    print("Четверг")
elif day == 5:
    print("Пятница")
elif day == 6:
    print("Суббота")
elif day == 7:
    print("Воскресенье")
else:
    print("Такого дня недели не существует")

#---------------------------------------------------------

x = int(input("Введите число: ")) # x>1000

if x < 0 and x >= 1000:
    print("Число отрицательное и больше 1000")
elif x < 10:
    if x % 2 == 0:
        print('1 digit chetnoe')
    else:
        print('1 digit ne chetnoe')
elif x < 100:
    print('2 digits')
elif x < 1000:
    print('3 digits')
else:
    print('4 digits or more')