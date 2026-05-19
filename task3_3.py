(x, A, B) = map(int, input().split())
#мне лень последовательно, так как формат вводе не указан


M = A > x
I = B > x
if M and I:
    print(2)
elif M:
    print('Mike')
elif I:
    print('Ivan')
else:
    print(0)