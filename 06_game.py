rooms = ('Библиотека', 'Зал стража', 'Башня')
inventory = []
completed = set()
items = {
    'ключ': 'Открывает первую дверь',
    'фонарь': 'Отпугивает стража',
    'верёвка': 'Помогает спуститься с башни'
}


def show_inventory():
    if not inventory:
        print('Инвентарь пуст')
        return
    for item in inventory:
        print(item, '—', items[item])


def library():
    print()
    print('Комната 1: Библиотека')
    print('Вы заперты в библиотеке старого замка.')
    print('На столе лежит закрытая коробка.')
    print('Введите «помощь», чтобы узнать команды.')

    while True:
        command = input('Действие: ').strip().lower()

        if command == 'помощь':
            print('осмотреть, ответить, взять ключ, открыть дверь')
            print('инвентарь, выход')

        elif command == 'осмотреть':
            print('На полке стоят три красные книги.')
            print('На коробке вопрос: сколько красных книг?')

        elif command == 'ответить':
            answer = input('Сколько красных книг? ').strip()
            if answer == '3':
                completed.add('коробка открыта')
                print('Верно! Коробка открылась. Внутри ключ.')
            else:
                print('Неверно. Осмотрите комнату ещё раз.')

        elif command == 'взять ключ':
            if 'коробка открыта' not in completed:
                print('Сначала откройте коробку.')
            elif 'ключ' in inventory:
                print('Ключ уже у вас.')
            else:
                inventory.append('ключ')
                print('Вы взяли ключ.')

        elif command == 'открыть дверь':
            if 'ключ' in inventory:
                completed.add(rooms[0])
                print('Вы открыли дверь и вышли из библиотеки.')
                return True
            print('Нужен ключ.')

        elif command == 'инвентарь':
            show_inventory()

        elif command == 'выход':
            return False

        else:
            print('Неизвестная команда. Введите «помощь».')


def guard_hall():
    print()
    print('Комната 2: Зал стража')
    print('Перед следующей дверью стоит страж.')
    print('На полу лежит фонарь.')
    print('Введите «помощь», чтобы узнать команды.')

    while True:
        command = input('Действие: ').strip().lower()

        if command == 'помощь':
            print('осмотреть, взять фонарь, использовать фонарь')
            print('ответить, открыть дверь, инвентарь, выход')

        elif command == 'осмотреть':
            print('В зале один страж. Он боится света.')
            print('На двери вопрос: сколько стражей в зале?')

        elif command == 'взять фонарь':
            if 'фонарь' in inventory:
                print('Фонарь уже у вас.')
            else:
                inventory.append('фонарь')
                print('Вы взяли фонарь.')

        elif command == 'использовать фонарь':
            if 'фонарь' not in inventory:
                print('Сначала возьмите фонарь.')
            elif 'страж ушёл' in completed:
                print('Страж уже ушёл.')
            else:
                completed.add('страж ушёл')
                print('Вы включили фонарь. Страж убежал.')

        elif command == 'ответить':
            answer = input('Сколько стражей? ').strip()
            if answer == '1':
                completed.add('ответ стража')
                print('Верно! Замок на двери щёлкнул.')
            else:
                print('Неверно. Осмотрите зал ещё раз.')

        elif command == 'открыть дверь':
            if 'страж ушёл' not in completed:
                print('Страж не даёт пройти.')
            elif 'ответ стража' not in completed:
                print('Сначала ответьте на вопрос двери.')
            else:
                completed.add(rooms[1])
                print('Вы прошли в башню.')
                return True

        elif command == 'инвентарь':
            show_inventory()

        elif command == 'выход':
            return False

        else:
            print('Неизвестная команда. Введите «помощь».')


def tower():
    print()
    print('Комната 3: Башня')
    print('Вы поднялись на башню. Внизу виден выход из замка.')
    print('На полу лежит верёвка.')
    print('Введите «помощь», чтобы узнать команды.')

    while True:
        command = input('Действие: ').strip().lower()

        if command == 'помощь':
            print('осмотреть, взять верёвку, использовать верёвку')
            print('ответить, выйти, инвентарь, выход')

        elif command == 'осмотреть':
            print('Верёвку можно привязать к перилам.')
            print('На стене вопрос: сколько комнат в замке?')
            print('Вы прошли:', ', '.join(rooms))

        elif command == 'взять верёвку':
            if 'верёвка' in inventory:
                print('Верёвка уже у вас.')
            else:
                inventory.append('верёвка')
                print('Вы взяли верёвку.')

        elif command == 'использовать верёвку':
            if 'верёвка' not in inventory:
                print('Сначала возьмите верёвку.')
            elif 'верёвка привязана' in completed:
                print('Верёвка уже привязана.')
            else:
                completed.add('верёвка привязана')
                print('Вы привязали верёвку к перилам.')

        elif command == 'ответить':
            answer = input('Сколько комнат? ').strip()
            if answer == str(len(rooms)):
                completed.add('ответ башни')
                print('Верно! Вы знаете путь к выходу.')
            else:
                print('Неверно. Осмотрите башню ещё раз.')

        elif command == 'выйти':
            if 'верёвка привязана' not in completed:
                print('Сначала привяжите верёвку.')
            elif 'ответ башни' not in completed:
                print('Сначала ответьте на вопрос.')
            else:
                completed.add(rooms[2])
                print('Вы спустились и выбрались из замка!')
                return True

        elif command == 'инвентарь':
            show_inventory()

        elif command == 'выход':
            return False

        else:
            print('Неизвестная команда. Введите «помощь».')


def main():
    print('Побег из замка')
    print('Пройдите три комнаты и найдите выход.')

    if not library():
        print('Игра остановлена.')
        return

    if not guard_hall():
        print('Игра остановлена.')
        return

    if not tower():
        print('Игра остановлена.')
        return

    print('Победа! Пройдено комнат:', len(completed & set(rooms)))


if __name__ == '__main__':
    main()
