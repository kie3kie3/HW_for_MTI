class Transport:
    def __init__(
            self, 
            name = 'testname',
            max_speed = 4321,
            mileage = 1234
    ):
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage
    

    def __str__(self):
        return f'Название ТС: "{self.name}"\nСкорость: {self.max_speed}\nПробег: {self.mileage}'
    

class Autobus(Transport):
    def __init__(self, name='testname', max_speed=4321, mileage=1234, seating_capacity=0):
        super().__init__(name, max_speed, mileage)
        self.seating_capacity = seating_capacity

    
    def __str__(self):
        return super().__str__() + f'\nКол-во сидячих мест: {self.seating_capacity}'
    

    def show_seating(self):
        return str(self)
    


ikarus = Autobus('Икарус', 120, 100000, 60)
print(ikarus)
