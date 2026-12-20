import math

while True:
    try:
        print('Введите число: ')
        a = int(input())
    except ValueError:
        print('Ошибка, введите число')
        continue

    print(f'Ваше число {a}')

    if a < 0:
        res = 'Нет'
        print(f'Положительное: {res}')
    elif a > 0:
        res = 'Да'
        print(f'Положительное: {res}')
    else:
        res = '0'
        print(f'Число: {res}')
    if a % 2 == 0:
        res = 'Да'
        print(f'Чётное: {res}')
    else:
        res = 'Нет'
        print(f'Чётное: {res}')

    if a % 3 == 0:
        res = 'Да'
        print(f'Делится без остатка на 3: {res}')
    else:
        res = 'Нет'
        print(f'Делится без остатка на 3: {res}')

    if a % 5 == 0:
        res = 'Да'
        print(f'Делится без остатка на 5: {res}')
    else:
        res = 'Нет'
        print(f'Делится без остатка на 5: {res}')

    if a >= 0 and math.isqrt(a) ** 2 == a:
        res = 'Да'
        print(f'Полный квадрат: {res}')
    else:
        res = 'Нет'
        print(f'Полный квадрат: {res}')

    if a < 2:
        res = 'Нет'
    else:
        res = 'Да'
        for i in range(2, int(a ** 0.5) + 1):
            if a % i == 0:
                res = 'Нет'
                break
    print(f'Простое: {res}')

    print(f'Количество цифр {len(str(abs(a)))}')

    while True:
        answer = input('Проверить ещё одно число? (да/нет): ').lower().strip()
        if answer == 'да':
            break
        elif answer == 'нет':
            print('Работа программы завершена')
            exit()
        else:
            print("Ошибка: пожалуйста, введите 'да' или 'нет'.")