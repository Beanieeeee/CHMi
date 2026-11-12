def derivatives(x, y, t):
    n = len(x)
    if n < 3 or len(y) != n or any(x[i] >= x[i+1] for i in range(n-1)):
        raise ValueError('Нужны не менее трех упорядоченных различных узлов')
    if not x[0] <= t <= x[-1]:
        raise ValueError('Точка вне таблицы')

    i = min(range(n), key=lambda j: abs(x[j] - t))
    i = max(1, min(i, n - 2))
    x0, x1, x2 = x[i-1:i+2]
    y0, y1, y2 = y[i-1:i+2]

    d01 = (y1 - y0) / (x1 - x0)
    d12 = (y2 - y1) / (x2 - x1)
    d012 = (d12 - d01) / (x2 - x0)
    first = d01 + d012 * (2*t - x0 - x1)
    second = 2 * d012
    return first, second, i

def main():
    x = [0.0, 1.0, 2.0, 3.0, 4.0]
    y = [0.0, 2.0, 3.4142, 4.7321, 6.0]
    t = 2.0
    print('Исходная таблица:')
    print(f'{"i":>3} {"x_i":>10} {"y_i":>12}')
    for i in range(len(x)):
        print(f'{i:3d} {x[i]:10.4f} {y[i]:12.4f}')
    first, second, i = derivatives(x, y, t)
    print(f'\nТочка x* = {t}')
    print('Использованные узлы:')
    for j in range(i-1, i+2):
        print(f'i = {j}: x = {x[j]}, y = {y[j]}')
    print(f"Первая производная: {first:.10f}")
    print(f"Вторая производная: {second:.10f}")


if __name__ == '__main__':
    main()
