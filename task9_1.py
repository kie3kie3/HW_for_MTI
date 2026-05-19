def factorial(l = [], n = 1):
    if n != 1:
        (f, l) = factorial(l, n - 1)    
        n = f * n
        l.insert(0, n)
    else:
        return 1, [1]
    return n, l


n = int(input())
(n, l) = factorial(n=n)
print(l)