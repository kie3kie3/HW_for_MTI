N = list(map(int, input().split()))
s = set()   
for elem in N:
    if elem in s:
        print('YES')
    else:
        print('NO')
    s.add(elem)