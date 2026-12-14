n = int(input('Введите диапазон: '))

max1 = 0
max2 = 0

for i in range(n):
    num = int(input('Введите натуральное число: '))
    if num > max1:
        max2 = max1
        max1 = num
    elif num > max2:
        max2 = num

print('Наибольшее число:', max1)
print('Второе по величине:', max2)