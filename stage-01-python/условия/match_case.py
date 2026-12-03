# LESSON 7. Условия. Match-case https://stepik.org/lesson/776692/step/1?unit=779115

x = str(input("Какой язык ты изучаешь?: "))

match x.capitalize():
    case "Python":
        print("Вы изучаете Python")
    case "Java":
        print("Вы изучаете Java")
    case "C++":
        print("Вы изучаете C++")
    case _:
        print("Вы изучаете другой язык программирования")


#---------------------------------------------------------
digit = int(input('Введите цифру: '))

match digit:
    case 0 | 1| 2:
        print('0, 1 или 2')
    case 3 | 4 | 5:
        print('3, 4 или 5')
    case 6 | 7 | 8:
        print('6, 7 или 8')
    case 9:
        print('9')
    case _:
        print('Неизвестная цифра')