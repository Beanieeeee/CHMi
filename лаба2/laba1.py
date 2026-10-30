import math

def f(x):
    return x * math.exp(x) + x ** 2 - 1

def df(x):
    return math.exp(x) * (x + 1) + 2 * x

def iterations(x, eps):
    count = 0

    while count < 10000:
        new_x = x - f(x) / 4
        count += 1
        diff = abs(new_x - x)
        x = new_x
        res = abs(f(x))

        print('Итерация:', count,
              'x:', x,
              'Изменение x:', diff,
              'Невязка:', res)

        if diff < eps and res < eps:
            return x, count

    raise ValueError('Метод простых итераций не сошелся')


def newton(x, eps):
    count = 0

    while count < 1000:
        der = df(x)

        if abs(der) < 1e-12:
            raise ValueError('Производная слишком близка к нулю')

        new_x = x - f(x) / der
        count += 1

        error = abs(new_x - x)
        x = new_x
        residual = abs(f(x))

        print('Итерация:', count,
              'x:', x,
              'Изменение x:', error,
              'Невязка:', residual)

        if error < eps and residual < eps:
            return x, count

    raise ValueError('Метод Ньютона не сошелся')


with open('2_1.txt', 'r') as file:
    x0 = float(file.readline())
    eps = float(file.readline())

print('Начальное приближение:', x0)
print('Точность:', eps)

print('\nМетод простых итераций:')
x1, count1 = iterations(x0, eps)

print('Корень:', x1)
print('Количество итераций:', count1)
print('Невязка:', abs(f(x1)))

print('\nМетод Ньютона:')
x2, count2 = newton(x0, eps)

print('Корень:', x2)
print('Количество итераций:', count2)
print('Невязка:', abs(f(x2)))

print('\nСравнение методов:')
print('Простые итерации:', count1, 'итераций')
print('Ньютон:', count2, 'итераций')
