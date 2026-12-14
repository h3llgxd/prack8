flag = True
for i in range(10):
    num = int(input('Введите число: '))
    if num % 2 != 0:
        flag = False

if flag:
    print('YES')
else:
    print('NO')