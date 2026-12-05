# LESSON >>> https://stepik.org/lesson/296614/step/1?unit=278348

i = int(input("Введите число: "))
print(f'{i} + 1 = {i + 1}')

while i < 10:
    i += 1  # i = i + 1
    print(f'{i} + 1 = {i + 1}')
print(f"Цикл завершен, тк {i + 1} >= 10")

#---------------------------------------------------------

password = 'qwerty'
k = i = input("Введите пароль: ")

while i != password:
    print("Пароль не верный")
    i = input("Введите пароль: ")

print("Пароль верный Доступ разрешен")