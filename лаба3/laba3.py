import matplotlib.pyplot as plt
from pathlib import Path


def solve_lu(A, b):
    n = len(A)
    U = [row.copy() for row in A]
    L = [[float(i == j) for j in range(n)] for i in range(n)]
    Pb = b.copy()
    for k in range(n):
        p = max(range(k, n), key=lambda i: abs(U[i][k]))
        if abs(U[p][k]) < 1e-12:
            raise ValueError('Вырожденная система')
        U[k], U[p] = U[p], U[k]
        Pb[k], Pb[p] = Pb[p], Pb[k]
        for j in range(k):
            L[k][j], L[p][j] = L[p][j], L[k][j]
        for i in range(k + 1, n):
            L[i][k] = U[i][k] / U[k][k]
            for j in range(k, n):
                U[i][j] -= L[i][k] * U[k][j]
    z = [0.0] * n
    for i in range(n):
        z[i] = Pb[i] - sum(L[i][j] * z[j] for j in range(i))
    a = [0.0] * n
    for i in range(n - 1, -1, -1):
        a[i] = (z[i] - sum(U[i][j] * a[j] for j in range(i + 1, n))) / U[i][i]
    return a


def least_squares(x, y, m):
    A = [[sum(t ** (k + j) for t in x) for j in range(m + 1)] for k in range(m + 1)]
    b = [sum(yi * xi ** k for xi, yi in zip(x, y)) for k in range(m + 1)]
    return solve_lu(A, b)


def value(a, x):
    return sum(ai * x ** i for i, ai in enumerate(a))


def mse(x, y, a):
    return sum((value(a, xi) - yi) ** 2 for xi, yi in zip(x, y)) / len(x)


def polynomial_string(a):
    s = f'{a[0]:.8f}'
    for i in range(1, len(a)):
        sign = ' + ' if a[i] >= 0 else ' - '
        power = 'x' if i == 1 else f'x^{i}'
        s += f'{sign}{abs(a[i]):.8f}*{power}'
    return s


def main():
    x = [0.1, 0.5, 0.9, 1.3, 1.7, 2.1]
    y = [-2.2026, -0.19315, 0.79464, 1.5624, 2.2306, 2.8419]
    print('Вариант 16. Исходные данные:')
    for xi, yi in zip(x, y):
        print(f'x = {xi:.2f}, y = {yi:.5f}')
    errors = {}
    xx = [min(x) + (max(x) - min(x)) * i / 400 for i in range(401)]
    plt.figure(figsize=(9, 6))
    plt.scatter(x, y, color='black', label='Исходные данные', zorder=5)
    for m in (1, 2, 3):
        a = least_squares(x, y, m)
        errors[m] = mse(x, y, a)
        print(f'\nМногочлен степени {m}:')
        for i, ai in enumerate(a):
            print(f'a{i} = {ai:.10f}')
        print(f'P{m}(x) = {polynomial_string(a)}')
        print(f'MSE{m} = {errors[m]:.10f}')
        plt.plot(xx, [value(a, t) for t in xx], label=f'P{m}(x)')
    print('\nСравнение ошибок:')
    for m in errors:
        print(f'MSE{m} = {errors[m]:.10f}')
    best = min(errors, key=errors.get)
    print(f'Лучшее приближение исходных данных: P{best}(x)')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.title('Метод наименьших квадратов — вариант 16')
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    path = Path(__file__).with_name('least_squares.png')
    plt.savefig(path, dpi=160)
    plt.close()
    print(f'График сохранён: {path}')


if __name__ == '__main__':
    main()
