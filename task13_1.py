class Cassa:
    def __init__(self, cash):
        self.cash = cash

    
    def top_up(self, X):
        self.cash += X

    
    def count_1000(self):
        print(self.cash // 1000)
    

    def take_away(self, X):
        if X > self.cash:
            print('Нема стока денях')
        else:
            self.cash -= X
        

