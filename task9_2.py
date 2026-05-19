# мне не нравиться структура типа:
# id: {
#   'name': {....}
#буду использовать:
#id: {
#   "name": name
#    "age": age
#   ...   
#}
#так как все равно по одному id у нас только один обьект, это пока лишняя вложенность
from collections import deque


command = ''
pets = {}
showBool = False


def show():
    for key in pets.keys():
        print(f'{pets[key]['name']}: ID - {key}')


def change_show_always():
    global showBool
    if showBool:
        showBool = False
    else:
        showBool = True


def toYear(n):
    if n == 1 or (n > 11 and str(n)[-1] == 1):
        return 'год'
    elif (n > 20 or n < 10) and str(n)[-1] in ['2', '3', '4']:
        return 'года'
    else:
        return 'лет'


def take_by_name(data):
    for key in pets.keys():
        if pets[key]['name'] == data:
            return key
        print('Такого имени нет')
    return False


def take_ID_from_user():
    print('Введите ID или имя питомца')
    data = input()
    try:
        ID  = int(data)
        if ID in pets:
            return ID
        else: 
            print('Нет такого ID')
            return 
    except:
        return take_by_name(data)


def take_age_from_user(age = False):
    if not age:
        age = input()
    b = True
    while b:
        try:
            age = int(age)
            b = False
        except:
            print('Ошибка: нужно ввести число! Попробуйте еще раз.')
            age = input()
    return age


def read():
    ID = work_with_user()
    if ID:
        pet = pets[ID]
        s = ''
        toRus = {
            'owner': 'Имя владельца',
            "pet": 'Это',
            'age' : 'Возраст питомца', 
            'name': "по кличке"
        }
        s = s + f'{toRus['pet']} {pet['pet']} {toRus['name']} {pet['name']}. '
        s = s + f'{toRus['owner']}: {pet['owner']}. '
        s = s + f'{toRus['age']}: {pet['age']} {toYear(pet['age'])}. '
        print(s)


def work_with_user():
    if showBool:
        show()
    return take_ID_from_user()


def update():
    ID = work_with_user()
    if ID:
        pet = pets[ID]
        toRus  = {
            'owner': 'Имя владельца',
            "pet": 'Вид питомца',
            'age' : 'Возраст питомца', 
            'name': "Кличка животного"
        }
        print('Либо введите новое значение, либо нажмите Enter')
        cases = ['owner', 'pet', 'age', 'name']
        for case in cases:
            print(f'{toRus[case]}, сейчас - {pet[case]}')
            data = input()
            if data:
                if case == 'age':
                    pet[case] = take_age_from_user(data)
                else:
                    pet[case] = data
        pets[ID] = pet
        print("Изменения внесены")


def delete():
    ID = work_with_user()
    if ID:
        print('Для удаления напишите "DELETE"')
        data = input()
        if data == 'DELETE':
            del pets[ID]
            print('Запись удалена')
    

def create():
    pet = {}
    print('Введите имя владельца')
    pet['owner'] = input()
    print('Введите вид питомца')
    pet['pet'] = input()
    print('Введите имя вашего питомца')
    pet['name'] = input()
    print('Введите возраст питомца')
    pet['age'] = take_age_from_user()
    if pets:
        newID = deque(pets, maxlen=1)[0] + 1
    else:
        newID = 1
    pets[newID] = pet
    print('Запись создана')
    

def help():
    print('create - создать новую запись')
    print('show - список всех питомцев')
    #я думал выводить список каждый раз когда мы вызываем следующие фунции, 
    #но это будет неуодбно если много записей
    print('show always - всегда показывать/скрыть список питомцев')
    print('read - информации о питомце')
    print('update - внести изменения в запись')
    print('delete - удалить запись')


print('help - вызвать подсказку')
while command != 'stop':
    print('Введите команду')
    command = input()
    match command:
        case 'help':
            help()
        case 'create':
            create()
        case 'show':
            show()
        case 'show always':
            change_show_always()
        case 'read':
            read()
        case 'update':
            update()
        case 'delete':
            delete()
        case _:
            print('Нет такой команды или совершена ошибка')