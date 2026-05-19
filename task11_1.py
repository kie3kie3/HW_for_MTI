from random import randint


def create(n, l = []):
    if n:
        l.append(randint(-100, 100))
        l = create(n - 1, l)
    return l


def show(l):
    if l:
        print(l[0])
        show(l[1:])
    else:
        print('Конец списка')       


show(create(randint(2, 1000)))
#show(list(map(int, input().split())))