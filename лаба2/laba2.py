import math

def f1(x1, x2, a):
    return a * x1 - math.cos(x2)

def f2(x1, x2, a):
    return a * x2 - math.exp(x1)

def iterations(x1, x2, a, eps):
    count = 0

    while count < 1000:
        new_x1 = math.cos(x2) / a
        new_x2 = math.exp(x1) / a

        error = max(abs(new_x1 - x1), abs(new_x2 - x2))

        x1 = new_x1
        x2 = new_x2
        count += 1

        residual = max(abs(f1(x1, x2, a)),
                       abs(f2(x1, x2, a)))

        print(count, x1, x2, error, residual)

        if error < eps and residual < eps:
            return x1, x2, count

    raise ValueError('Метод простых итераций не сошелся')


def newton(x1, x2, a, eps):
    count = 0

    while count < 1000:
        F1 = f1(x1, x2, a)
        F2 = f2(x1, x2, a)

        determinant = a * a + math.sin(x2) * math.exp(x1)

        if abs(determinant) < 1e-12:
            raise ValueError('Определитель близок к нулю')

        dx1 = (-a * F1 + math.sin(x2) * F2) / determinant
        dx2 = (-math.exp(x1) * F1 - a * F2) / determinant

        new_x1 = x1 + dx1
        new_x2 = x2 + dx2

        error = max(abs(new_x1 - x1), abs(new_x2 - x2))

        x1 = new_x1
        x2 = new_x2
        count += 1

        residual = max(abs(f1(x1, x2, a)),
                       abs(f2(x1, x2, a)))

        print(count, x1, x2, error, residual)

        if error < eps and residual < eps:
            return x1, x2, count

    raise ValueError('Метод Ньютона не сошелся')


with open('2_2.txt', 'r') as file:
    a = float(file.readline())
    x1 = float(file.readline())
    x2 = float(file.readline())
    eps = float(file.readline())

print('Параметр a:', a)
print('Начальное приближение:', x1, x2)
print('Точность:', eps)

print('\nМетод простых итераций:')
x1_iter, x2_iter, count1 = iterations(x1, x2, a, eps)
print('Решение:', x1_iter, x2_iter)
print('Количество итераций:', count1)

print('\nМетод Ньютона:')
x1_newton, x2_newton, count2 = newton(x1, x2, a, eps)
print('Решение:', x1_newton, x2_newton)
print('Количество итераций:', count2)

print('\nСравнение методов:')
print('Простые итерации:', count1)
print('Ньютон:', count2)
