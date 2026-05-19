(a, b) = map(int, input().split())
even = 0
#можно что то вроде range (x, y, 2), но мне лень думать об x и y
#если я правильно понял отрезок включает концы, интервал не включает...
for i in range(a, b + 1):
    if i % 2 == 0:
        even += 1
print(even)