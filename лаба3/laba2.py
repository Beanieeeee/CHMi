import matplotlib.pyplot as plt

def sweep(low, main, high, rhs):
    n = len(main)
    P = [0.0] * n
    Q = [0.0] * n
    P[0] = -high[0] / main[0]
    Q[0] = rhs[0] / main[0]
    for i in range(1, n):
        denom = main[i] + low[i] * P[i - 1]
        P[i] = -high[i] / denom
        Q[i] = (rhs[i] - low[i] * Q[i - 1]) / denom
    result = [0.0] * n
    result[-1] = Q[-1]
    for i in range(n - 2, -1, -1):
        result[i] = P[i] * result[i + 1] + Q[i]
    return result

def spline(x, y):
    n = len(x) - 1
    h = [x[i + 1] - x[i] for i in range(n)]
    low = [0.0] * (n + 1)
    main = [0.0] * (n + 1)
    high = [0.0] * (n + 1)
    rhs = [0.0] * (n + 1)
    main[0] = main[n] = 1.0  # c[0] = c[n] = 0
    for i in range(1, n):
        low[i] = h[i - 1]
        main[i] = 2 * (h[i - 1] + h[i])
        high[i] = h[i]
        rhs[i] = 3 * ((y[i + 1] - y[i]) / h[i]
                      - (y[i] - y[i - 1]) / h[i - 1])
    c = sweep(low, main, high, rhs)
    a = y[:-1]
    b = [(y[i + 1] - y[i]) / h[i] - h[i] * (2*c[i] + c[i+1]) / 3
         for i in range(n)]
    d = [(c[i+1] - c[i]) / (3*h[i]) for i in range(n)]
    return a, b, c[:-1], d


def value(x, a, b, c, d, i, t):
    z = t - x[i]
    return a[i] + b[i]*z + c[i]*z**2 + d[i]*z**3

def find_interval(x, t):
    for i in range(len(x) - 1):
        if x[i] <= t <= x[i + 1]:
            return i
    raise ValueError('Точка вне интервала интерполяции')

def main():
    x = [0.1, 0.5, 0.9, 1.3, 1.7]
    y = [-2.2026, -0.19315, 0.79464, 1.5624, 2.2306]
    t = 0.8
    a, b, c, d = spline(x, y)
    print('Исходные узлы:')
    for i in range(len(x)):
        print(f'x[{i}] = {x[i]:.5f}, y[{i}] = {y[i]:.5f}')
    print('\nКоэффициенты сплайна:')
    for i in range(len(a)):
        print(f'Участок {i+1}: [{x[i]}, {x[i+1]}]')
        print(f'a = {a[i]:.8f}, b = {b[i]:.8f}, c = {c[i]:.8f}, d = {d[i]:.8f}')
        print(f'S(x) = {a[i]:.8f} {b[i]:+.8f}*(x-{x[i]}) {c[i]:+.8f}*(x-{x[i]})^2 {d[i]:+.8f}*(x-{x[i]})^3')
    i = find_interval(x, t)
    s = value(x, a, b, c, d, i, t)
    print(f'\nx* = {t}; участок {i+1}: [{x[i]}, {x[i+1]}]')
    print(f'S(x*) = {s:.10f}')
    print('\nПроверка прохождения через узлы (оба конца каждого участка):')
    for i in range(len(a)):
        for j in (i, i+1):
            v = value(x, a, b, c, d, i, x[j])
            print(f'Участок {i+1}, x = {x[j]}: S = {v:.10f}, y = {y[j]:.10f}, ошибка = {abs(v-y[j]):.3e}')
    print('\nГраничные условия:')
    print(f"S''({x[0]}) = {2*c[0]:.3e}")
    print(f"S''({x[-1]}) = {2*c[-1]+6*d[-1]*(x[-1]-x[-2]):.3e}")
    plt.figure(figsize=(9, 5))
    for i in range(len(a)):
        points = [x[i] + (x[i+1]-x[i])*j/100 for j in range(101)]
        values = [value(x, a, b, c, d, i, p) for p in points]
        plt.plot(points, values, label=f'Участок {i+1}')
    plt.scatter(x, y, color='black', label='Узлы', zorder=4)
    plt.scatter([t], [s], color='red', label='Заданная точка', zorder=5)
    plt.xlabel('x')
    plt.ylabel('S(x)')
    plt.title('Натуральный кубический сплайн — вариант 16')
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig('spline.png', dpi=160)
    plt.close()
    print('\nГрафик сохранён в spline.png')

if __name__ == '__main__':
    main()
