#функция нужна, чтобы return прекратил работу после 0
def Description(n):
    if n == 0:
        return "нулевое число"
    ans = ''
    if n > 0: 
        ans = 'положительное '
    else:
        ans = "отрицательное "
    if n % 2 == 0:
        ans = ans + 'четное '
    else:
        ans = ans + "нечетное "
        print("число не является четным")
    ans = ans + 'число'
    return ans

n = int(input())


print(Description(n))

