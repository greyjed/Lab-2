number = int(input('Введіть номер (0-36): '))
if number < 0 or number > 36:
    print('Невірний номер!')
elif number == 0:
    print('зелений')
elif 1 <= number <= 10:
    if number % 2 == 0:
        print('чорний')
    else:
        print('червоний')
elif 11 <= number <= 18:
    if number % 2 == 0:
        print('червоний')
    else:
        print('чорний')
elif 19 <= number <= 28:
    if number % 2 == 0:
        print('чорний')
    else:
        print('червоний')
elif 29 <= number <= 36:
    if number % 2 == 0:
        print('червоний')
    else:
        print('чорний')
