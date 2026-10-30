
import math
import matplotlib.pyplot as plt


def f(x):
    return x * math.exp(x) + x ** 2 - 1


x_values = []
y_values = []

for i in range(101):
    x = i / 100
    x_values.append(x)
    y_values.append(f(x))


with open('2_1.txt', 'r') as file:
    x0 = float(file.readline())


plt.plot(x_values, y_values, label='f(x)')
plt.axhline(0, color='black')
plt.axvline(x0, color='red', linestyle='--', label='x0 = 0.5')

plt.xlabel('x')
plt.ylabel('f(x)')
plt.title('График функции варианта 16')

plt.grid()
plt.legend()

plt.savefig('graph_2_1.png', dpi=300, bbox_inches='tight')
plt.show()
