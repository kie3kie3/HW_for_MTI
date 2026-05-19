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
    


Autobus = Transport('Икарус', 100500, 0)
print(Autobus)
