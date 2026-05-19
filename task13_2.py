from math import gcd


#class Torttle:
class Cherepashka:
    def __init__(self, s = 1, x = 0, y = 0):
        self.s = s
        self.x = x
        self.y = y


    def go_up(self):
        self.y += self.s
    

    def go_down(self):
        self.y -= self.s


    def go_left(self):
        self.x -= self.s


    def go_right(self):
        self.x += self.s


    def evolve(self):
        self.s += 1
    

    def degrade(self):
        if self.s - 1 <= 0:
            print('Черепашка хуже некуда, остановись!')
        else:
            self.s -= 1
    

    def count_moves(self, x, y):
        #час ночи, gpt использовать не хочу, сам тоже, две средних задачки на leetcode 
        #на сегодня уже решил, думать не получается, поэтому очевидно не оптимальное решение 
        #через нахождение НОД:
        d = gcd(x, y)
        jupms = (x + y) // d
        print(d - 1 + jupms)
        

Tortila = Cherepashka()
(x, y) = map(int, input().split())
Tortila.count_moves(x, y)
