numbers = []
n = int(input())
for i in range(n):
    a = int(input())
    numbers.append(a)


numbers = numbers[::-1]
print(*numbers, sep=' ')