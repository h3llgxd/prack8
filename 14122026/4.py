m = int(input('Введите стартовое количество организмов: '))
p = int(input('Введите среднесуточное увеличение в процентах: '))
n = int(input('Введите количество дней для размножения: '))

count = m

for day in range(1, n + 1):
    print(day, count)
    plus = (count * p) // 100

    count += plus