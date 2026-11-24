import math
from laba1 import ed_Matrix, copy_matrix, matrix_mult


def file_op(name):
    with open(name, 'r') as f:
        n = int(f.readline())
        A = [list(map(float, f.readline().split())) for _ in range(n)]
    return n, A


def QR(A):
    n = len(A)
    Q = ed_Matrix(n)
    R = copy_matrix(A)

    for j in range(n - 1):
        x = [R[i][j] for i in range(j, n)]
        norm_x = math.sqrt(sum(value * value for value in x))
        if norm_x < 1e-14:
            continue

        v = x.copy()
        v[0] += math.copysign(norm_x, x[0])
        norm_v_sq = sum(value * value for value in v)
        if norm_v_sq < 1e-28:
            continue

        for k in range(j, n):
            projection = sum(v[t] * R[j + t][k] for t in range(len(v)))
            factor = 2.0 * projection / norm_v_sq
            for t in range(len(v)):
                R[j + t][k] -= factor * v[t]

        for i in range(n):
            projection = sum(Q[i][j + t] * v[t] for t in range(len(v)))
            factor = 2.0 * projection / norm_v_sq
            for t in range(len(v)):
                Q[i][j + t] -= factor * v[t]

        for i in range(j + 1, n):
            if abs(R[i][j]) < 1e-10:
                R[i][j] = 0.0

    return Q, R


def matrix_error(A):
    n = len(A)
    s = 0.0
    for i in range(1, n):
        for j in range(i):
            s += A[i][j] ** 2
    return math.sqrt(s)


def QR_method(A, eps):
    n = len(A)
    count = 0
    while matrix_error(A) > eps:
        Q, R = QR(A)
        A = matrix_mult(R, Q, n)
        count += 1
        if count >= 10000:
            print('Метод не сошелся за 10000 итераций')
            break
    return A, count


if __name__ == '__main__':
    n, A = file_op('5laba.txt')
    print('Исходная матрица:')
    for row in A:
        print(row)

    Q, R = QR(A)
    print('Матрица Q:')
    for row in Q:
        print(row)
    print('Матрица R:')
    for row in R:
        print(row)

    print('Проверка Q * R:')
    B = matrix_mult(Q, R, n)
    for row in B:
        print(row)

    for eps in [0.01, 0.0001, 0.000001]:
        D, count = QR_method(copy_matrix(A), eps)
        print('Точность:', eps)
        print('Итераций:', count)
        print('Собственные значения (диагональные элементы):')
        for i in range(n):
            print(D[i][i])
