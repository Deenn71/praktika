import argparse
import math
import sys
from datetime import datetime

LOG_FILE = 'errors.log'


def log_error(exc, message):
    """Записывает ошибку в errors.log (режим добавления)."""
    with open(LOG_FILE, 'a', encoding='utf-8') as f:
        f.write(f'[{datetime.now():%Y-%m-%d %H:%M:%S}] {type(exc).__name__}:\n')
        f.write(f'{exc}.\n')
        f.write(f'Message: {message}.\n\n')


def build_parser():
    parser = argparse.ArgumentParser(
        description='Проверка характеристик числа.'
    )
    parser.add_argument('a', help='анализируемое число')
    parser.add_argument('--prime', action='store_true',
                        help='проверить, является ли число простым')
    parser.add_argument('--even', action='store_true',
                        help='проверить, является ли число чётным')
    parser.add_argument('--square', action='store_true',
                        help='проверить, является ли число полным квадратом')
    parser.add_argument('--all', action='store_true',
                        help='выполнить полный анализ числа')
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    while True:
        try:
            a = int(args.a)
        except ValueError as e:
            log_error(e, f"Ошибка при преобразовании '{args.a}' в целое число")
            print(f"Ошибка: '{args.a}' не является корректным целым числом.")
            sys.exit(1)

        print(f'Ваше число {a}')

        do_all = args.all
        do_prime = args.prime or do_all
        do_even = args.even or do_all
        do_square = args.square or do_all

        if do_all:
            if a < 0:
                res = 'Нет'
                print(f'Положительное: {res}')
            elif a > 0:
                res = 'Да'
                print(f'Положительное: {res}')
            else:
                res = '0'
                print(f'Число: {res}')

        if do_even:
            if a % 2 == 0:
                res = 'Да'
                print(f'Чётное: {res}')
            else:
                res = 'Нет'
                print(f'Чётное: {res}')

        if do_all:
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

        if do_square:
            if a >= 0 and math.isqrt(a) ** 2 == a:
                res = 'Да'
                print(f'Полный квадрат: {res}')
            else:
                res = 'Нет'
                print(f'Полный квадрат: {res}')

        if do_prime:
            if a < 2:
                res = 'Нет'
            else:
                res = 'Да'
                for i in range(2, int(a ** 0.5) + 1):
                    if a % i == 0:
                        res = 'Нет'
                        break
            print(f'Простое: {res}')

        if do_all:
            print(f'Количество цифр {len(str(abs(a)))}')

        if not (do_prime or do_even or do_square or do_all):
            print('Не указаны параметры анализа. Используйте --prime, --even, --square или --all.')

        while True:
            answer = input('Проверить ещё одно число? (да/нет): ').lower().strip()
            if answer == 'да':
                break
            elif answer == 'нет':
                print('Работа программы завершена')
                exit()
            else:
                print("Ошибка: пожалуйста, введите 'да' или 'нет'.")

        if answer == 'нет':
            break


if __name__ == '__main__':
    main()
    
"""Примеры:"""
"""python praktika.py 49 --prime --square"""
"""py praktika.py 120 --all"""
"""py praktika.py abc --prime"""