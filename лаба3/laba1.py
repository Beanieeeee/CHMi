import math
import matplotlib.pyplot as plt

def f(x):
    return math.log(x) + x

def lagrange(x, y, t):
    result = 0.0
    for i in range(len(x)):
        term = y[i]
        for j in range(len(x)):
            if i != j:
                term *= (t - x[j]) / (x[i] - x[j])
        result += term
    return result

def divided_differences(x, y):
    n = len(x)
    table = [[0.0] * n for _ in range(n)]
    for i in range(n):
        table[i][0] = y[i]
    for k in range(1, n):
        for i in range(n - k):
            table[i][k] = (table[i + 1][k - 1] - table[i][k - 1]) / (x[i + k] - x[i])
    return table


def newton(x, table, t):
    result = table[0][0]
    product = 1.0
    for k in range(1, len(x)):
        product *= t - x[k - 1]
        result += table[0][k] * product
    return result


def lagrange_string(x, y):
    terms = []
    for i in range(len(x)):
        denominator = 1.0
        factors = []
        for j in range(len(x)):
            if i != j:
                denominator *= x[i] - x[j]
                factors.append(f'(x - {x[j]:g})')
        terms.append(f'{y[i] / denominator:+.10f} * ' + ' * '.join(factors))
    return ' '.join(terms)


def newton_string(x, table):
    terms = [f'{table[0][0]:.10f}']
    for k in range(1, len(x)):
        factors = ' * '.join(f'(x - {x[j]:g})' for j in range(k))
        terms.append(f'{table[0][k]:+.10f} * {factors}')
    return ' '.join(terms)


def solve(x, x_star, label):
    y = [f(t) for t in x]
    table = divided_differences(x, y)
    print(f'\nПодпункт {label}')
    print('Исходные узлы:')
    print(f'{"i":>3} {"x_i":>12} {"y_i":>15}')
    for i in range(len(x)):
        print(f'{i:3d} {x[i]:12.6f} {y[i]:15.9f}')
    print('\nL(x) =', lagrange_string(x, y))
    print('\nТаблица разделённых разностей:')
    print(f'{"x_i":>10}' + ''.join(f"{'Порядок ' + str(k):>16}" for k in range(len(x))))
    for i in range(len(x)):
        print(f'{x[i]:10.4f}' + ''.join(f'{table[i][k]:16.9f}' for k in range(len(x) - i)))
    print('\nN(x) =', newton_string(x, table))
    l = lagrange(x, y, x_star)
    n = newton(x, table, x_star)
    exact = f(x_star)
    print(f'\nx* = {x_star:g}')
    print(f'L(x*) = {l:.12f}')
    print(f'N(x*) = {n:.12f}')
    print(f'f(x*) = {exact:.12f}')
    print(f'Погрешность Лагранжа: {abs(l - exact):.12f}')
    print(f'Погрешность Ньютона: {abs(n - exact):.12f}')
    print(f'Разность L(x*) - N(x*): {l - n:.3e}')
    grid = [x[0] + (x[-1] - x[0]) * i / 400 for i in range(401)]
    plt.figure(figsize=(9, 5))
    plt.plot(grid, [f(t) for t in grid], label='f(x) = ln(x) + x')
    plt.plot(grid, [lagrange(x, y, t) for t in grid], '--', label='Лагранж')
    plt.plot(grid, [newton(x, table, t) for t in grid], ':', linewidth=2, label='Ньютон')
    plt.scatter(x, y, color='black', label='Узлы', zorder=4)
    plt.scatter([x_star], [exact], marker='x', s=90, label='(x*, f(x*))', zorder=5)
    plt.scatter([x_star], [l], marker='D', label='(x*, L(x*) = N(x*))', zorder=5)
    plt.title(f'Вариант 16, подпункт {label}')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig(f'interpolation_{label}.png', dpi=150)

if __name__ == '__main__':
    solve([0.1, 0.5, 0.9, 1.3], 0.8, 'A')
    solve([0.1, 0.5, 1.1, 1.3], 0.8, 'B')
    plt.close('all')
