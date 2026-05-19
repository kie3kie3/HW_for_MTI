from random import randint


def create_matrix(n, m):
    matrix = []
    for i in range(n):
        matrix.append([])
        for j in range(m):
            matrix[i].append(randint(-100, 100))
    return matrix


def summ_matrix(m1, m2):
    res = []
    for i in range(len(m1)):
        res.append([])
        for j in range(len(m1[0])):
            res[i].append(m1[i][j] + m2[i][j])
    return res


def printMatrix(m):
    for elem in m:
        print(' '.join(map(str, elem)))


n = randint(1, 20)
m = randint(1, 20)
#(n, m) = map(int, input().split())


matr1 = create_matrix(n, m)
matr2 = create_matrix(n, m)
print('Первая матрица')
printMatrix(matr1)
print('Вторая матрица')
printMatrix(matr2)
summ = summ_matrix(matr1, matr2)
print('Суммарная матрица')
printMatrix(summ)
