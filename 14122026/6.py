import random

number = random.randint(1,10)
flag = False

for i in range(1,4):
    guess = int(input('Отгадайте число: '))
    if guess == number:
        print('Угадали!')
        flag = True
        break
    else:
        print('Неправильно!')
        if guess < number:
            print('Загаданное число больше!')
        else:
            print('Загаданное число меньше!')

if not flag:
    print('Попытки закончились, загаданное число:', number)