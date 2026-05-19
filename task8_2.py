#ну, допустим можно и так, python такие числа позволяет, благодаря динамическим переменным
import random
a = random.randint(-1000, 1000)
b = random.randint(-1000, 1000)
if a > b:
    c = -1
else: 
    c = 1
d = {}
print(a, b)
for i in range(a, b + 1, c):
    d[i] = i ** i
print(d)