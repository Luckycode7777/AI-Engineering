# LESSON >>> https://stepik.org/lesson/296614/step/1?unit=278348

i = int(input("Введите число: "))
print(f'{i} + 1 = {i + 1}')

while i < 10:
    i += 1  # i = i + 1
    print(f'{i} + 1 = {i + 1}')
print(f"Цикл завершен, тк {i + 1} >= 10")

#--------------------------------------------------------- ENTER YOU PASSWORD

password = 'qwerty'

i = input("Введите пароль: ")

pop = 3
while i != password:    
        pop -= 1
        print("Пароль не верный")
        print(f'Осталось попыток: {pop}')
        if pop == 0:
            print("Вы превысили количество попыток")
            break
        i = input("Введите пароль: ")
else:
    print("Пароль верный Доступ разрешен")
     

#---------------------------------------------------------
a = [1, 2, 3, 4] * 5

while 3 in a:
    a.remove(3)
    print(a)
    if 3 not in a:
        while 2 in a:
            a.remove(2)
            print(a)
            if 2 not in a:
                while 4 in a:
                    a.remove(4)
                    print(a)
                    if 4 not in a:
                        while 1 in a:
                            a.remove(1)
                            print(a)
                            if len(a) >= 1:
                                a.remove(1)

#---------------------------------- https://stepik.org/lesson/296955/step/4?unit=278683
#----------- Нахождение всех делителей числа ------------------------------------------
n = int(input())

i = 1
while i<=n:
    if n % i == 0:
        print(i, end=' ')
    i +=1

#--------------------------------------
n = int(input())

i = 1
while i <= n // 2:
    if n % i == 0:
        print(i, end=' ')
    i += 1
print(n)