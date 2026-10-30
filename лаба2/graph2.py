
import math
import matplotlib.pyplot as plt


x_values = []
y1_values = []
y2_values = []

for i in range(501):
    x = i / 1000

    x_values.append(x)
    y1_values.append(math.acos(2 * x))
    y2_values.append(math.exp(x) / 2)


plt.plot(x_values, y1_values, label='2*x1 = cos(x2)')
plt.plot(x_values, y2_values, label='2*x2 = exp(x1)')

plt.scatter(0.4, 0.7, color='red',
            label='Начальное приближение (0.4, 0.7)')

plt.xlabel('x1')
plt.ylabel('x2')
plt.title('Система нелинейных уравнений. Вариант 16')

plt.grid()
plt.legend()

plt.savefig('graph_2_2.png', dpi=300, bbox_inches='tight')
plt.show()
