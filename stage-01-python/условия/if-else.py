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

    
