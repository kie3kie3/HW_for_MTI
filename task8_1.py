def toYear(n):
    if n == 1 or (n > 11 and str(n)[-1] == 1):
        return 'год'
    elif (n > 20 or n < 10) and str(n)[-1] in ['2', '3', '4']:
        return 'года'
    else:
        return 'лет'


def prntDict(d, name):
    s = ''
    toRus = {
        'owner': 'Имя владельца',
        "pet": 'Это',
        'age' : 'Возраст питомца', 
        'name': "по кличке"
    }
    s = s + f'{toRus['pet']} {d['pet']} {toRus['name']} {name}. '
    s = s + f'{toRus['owner']}: {d['owner']}. '
    s = s + f'{toRus['age']}: {d['age']} {toYear(d['age'])}. '
    print(s)



def inputData():
    d = {}
    print('Представьтесь пожалуйста')
    d['owner'] = input()
    print('Введите вид питомца')
    d['pet'] = input()
    print('Введите имя вашего питомца')
    name = input()
    print('Введите возраст питомца')
    d['age'] = int(input())
    return name, d


pets = {}
(name, d) = inputData()
pets[name] = d
prntDict(d, name)
