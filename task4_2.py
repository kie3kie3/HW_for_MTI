X = int(input())
div = 0
for i in range(1, X // 2 + 1):
    if X % i == 0:
        div += 1
#(включая 1 и само число)
print(div + 1)
