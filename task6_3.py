m = int(input())
n = int(input())
N = list(map(int, input().split()))
M = 0
N.sort()
i = 1
while (i < n - 1) and N[i] + N[i - 1] <= m: 
    i += 2
    M += 1
print(M + n - i +(n % 2))
