import math

def f(x):
    return x**2 / (x**4 + 256)

def left(a, h, n):
    return h * sum(f(a + i*h) for i in range(n))

def right(a, h, n):
    return h * sum(f(a + i*h) for i in range(1, n+1))

def middle(a, h, n):
    return h * sum(f(a + (i+0.5)*h) for i in range(n))

def trapezoid(a, h, n):
    return h * ((f(a) + f(a+n*h))/2 + sum(f(a+i*h) for i in range(1,n)))

def simpson(a, h, n):
    if n % 2:
        raise ValueError('Для метода Симпсона n должно быть четным')
    return h/3 * (f(a) + f(a+n*h) + sum((4 if i%2 else 2)*f(a+i*h) for i in range(1,n)))

def runge_romberg(I1, I2, h1, h2, p):
    correction = (I2-I1)/((h1/h2)**p-1)
    return I2+correction, abs(correction)

def primitive(x):
    t = x/4
    s = math.sqrt(2)
    return (math.log((t*t-s*t+1)/(t*t+s*t+1))/(4*s)
            + (math.atan(s*t-1)+math.atan(s*t+1))/(2*s))/4

def main():
    a, b = 0, 2
    h1, h2 = 0.5, 0.25
    n1, n2 = round((b-a)/h1), round((b-a)/h2)
    exact = primitive(b)-primitive(a)
    methods = [('Левые прям.', left, 1), ('Правые прям.', right, 1),
               ('Средние прям.', middle, 2), ('Трапеции', trapezoid, 2),
               ('Симпсон', simpson, 4)]
    print('Вариант 16: f(x) = x^2 / (x^4 + 256)')
    print(f'[{a}, {b}], h1={h1}, h2={h2}, n1={n1}, n2={n2}')
    print(f'Точное значение: {exact:.12f}')
    print(f'{"Метод":<16} {"I(h1)":>14} {"I(h2)":>14} {"p":>2} {"I уточн.":>14} {"Оценка h2":>14} {"Ошибка h1":>14} {"Ошибка h2":>14} {"Ошибка уточн.":>14}')
    results = []
    for name, method, p in methods:
        I1, I2 = method(a,h1,n1), method(a,h2,n2)
        refined, estimate = runge_romberg(I1,I2,h1,h2,p)
        e1, e2, er = abs(I1-exact), abs(I2-exact), abs(refined-exact)
        results.append((name,e1,e2,er))
        print(f'{name:<16} {I1:14.10f} {I2:14.10f} {p:2d} {refined:14.10f} {estimate:14.6e} {e1:14.6e} {e2:14.6e} {er:14.6e}')
    for i, label in [(1,'h1'),(2,'h2'),(3,'после уточнения')]:
        best = min(results,key=lambda r:r[i])
        print(f'Лучший метод ({label}): {best[0]}, ошибка {best[i]:.6e}')


if __name__ == '__main__':
    main()
