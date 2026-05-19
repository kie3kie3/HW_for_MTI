N = input()
N = None #а почему нет...
nums = list(map(int, input().split()))
nums = nums[-1:] + nums[:-1]
print(nums)