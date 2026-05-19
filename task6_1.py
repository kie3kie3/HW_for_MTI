N = int(input())
nums = []
for i in range(N):
    nums.append(int(input()))
#nums = nums[::-1]
#print(*nums, sep=' ')
s = ''
for elem in nums:
    sep = sep + str(elem) + ' '
