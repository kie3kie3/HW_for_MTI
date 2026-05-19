N = int(input())
zeros = 0


for i in range(N):
    n = int(input())
    if n == 0:
        zeros += 1
print(zeros)