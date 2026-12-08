from math import isclose


def f(x, y, z):
    return (2*x*z - 2*y)/(x*x - 1)


def exact(x):
    return x*x + x + 1


def rk_step(x, y, z, h):
    k1, l1 = z, f(x, y, z)
    k2 = z + h*l1/2
    l2 = f(x+h/2, y+h*k1/2, z+h*l1/2)
    k3 = z + h*l2/2
    l3 = f(x+h/2, y+h*k2/2, z+h*l2/2)
    k4 = z + h*l3
    l4 = f(x+h, y+h*k3, z+h*l3)
    return y+h*(k1+2*k2+2*k3+k4)/6, z+h*(l1+2*l2+2*l3+l4)/6


def solve(h, method):
    if h <= 0:
        raise ValueError("Шаг должен быть положительным")
    n = round(1/h)
    if h <= 0 or not isclose(n*h, 1):
        raise ValueError('Шаг должен делить длину отрезка')
    x = [2+i*h for i in range(n+1)]
    y, z = [7.0], [5.0]
    for i in range(n):
        if method == 'Euler':
            yn = y[i]+h*z[i]
            zn = z[i]+h*f(x[i], y[i], z[i])
        elif method == 'RK4' or (method == 'Adams' and i < 3):
            yn, zn = rk_step(x[i], y[i], z[i], h)
        elif method == 'Adams':
            g = [f(x[j], y[j], z[j]) for j in range(i-3, i+1)]
            yn = y[i]+h*(55*z[i]-59*z[i-1]+37*z[i-2]-9*z[i-3])/24
            zn = z[i]+h*(55*g[3]-59*g[2]+37*g[1]-9*g[0])/24
        else:
            raise ValueError('Неизвестный метод')
        y.append(yn)
        z.append(zn)
    return x, y


def main():
    h = float(input('Шаг h (например 0.1): ') or '0.1')
    for method, p in [('Euler', 1), ('RK4', 4), ('Adams', 4)]:
        x, y = solve(h, method)
        _, fine = solve(h/2, method)
        print('\n', method, 'p =', p)
        print('x        y(h)          y(h/2)        exact         error(h)      Runge(h/2)')
        for i, t in enumerate(x):
            print(f'{t:5.2f} {y[i]:14.9f} {fine[2*i]:14.9f} {exact(t):14.9f} {abs(y[i]-exact(t)):12.3e} {abs(fine[2*i]-y[i])/(2**p-1):12.3e}')
        print('Max error h:', max(abs(v-exact(t)) for t,v in zip(x,y)))


if __name__ == '__main__':
    main()
