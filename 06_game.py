rooms = ('Библиотека', 'Зал стража', 'Мост', 'Выход')
inventory = []
completed = set()
items = {
    'карта': 'На ней отмечены четыре комнаты.',
    'ключ': 'Медный ключ от зала стража.',
    'фонарь': 'Поможет пройти мимо стража.',
    'верёвка': 'Её можно привязать к мосту.',
    'жетон': 'На жетоне написана цифра 4.'
}
clues = {'Библиотека': 3, 'Зал стража': 1, 'Мост': 4}


def show_inventory():
    if inventory:
        print('У вас:', ', '.join(inventory))
    else:
        print('Инвентарь пуст')


def show_items():
    for item in inventory:
        print(item + ': ' + items[item])


def get_command():
    return input('Ваше действие: ').strip().lower()


def library():
    print()
    print('Уровень 1. Библиотека')
    print('Вы проснулись в старом замке.')
    print('На столе лежит карта. На шкафу стоит закрытая шкатулка.')
    print('За дверью слышны шаги стража.')
    print('Напишите «помощь», чтобы увидеть команды.')
    box_open = False

    while True:
        command = get_command()

        if command == 'помощь':
            print('осмотреть, взять карту, открыть шкатулку, взять ключ')
            print('инвентарь, предметы, выйти')

        elif command == 'осмотреть':
            print('На полке три красные книги.')
            print('На шкатулке написано: «Сколько красных книг?»')
            print('Рядом лежит карта.')

        elif command == 'взять карту':
            if 'карта' in inventory:
                print('Карта уже у вас.')
            else:
                inventory.append('карта')
                print('Вы взяли карту.')

        elif command == 'открыть шкатулку':
            if box_open:
                print('Шкатулка уже открыта.')
            else:
                answer = input('Сколько красных книг? ').strip()
                if answer == str(clues['Библиотека']):
                    box_open = True
                    print('Шкатулка открылась. Внутри ключ.')
                else:
                    print('Неверный ответ. Посмотрите на полку.')

        elif command == 'взять ключ':
            if not box_open:
                print('Сначала откройте шкатулку.')
            elif 'ключ' in inventory:
                print('Ключ уже у вас.')
            else:
                inventory.append('ключ')
                completed.add(rooms[0])
                print('Вы взяли ключ и открыли следующую дверь.')
                return True

        elif command == 'инвентарь':
            show_inventory()

        elif command == 'предметы':
            show_items()

        elif command == 'выйти':
            return False

        else:
            print('Неизвестная команда. Напишите «помощь».')


def guard_hall():
    print()
    print('Уровень 2. Зал стража')
    print('Дверь открыта, но в зале стоит страж.')
    print('Слева на полке лежит фонарь.')
    print('Страж боится яркого света.')
    guard_gone = False

    while True:
        command = get_command()

        if command == 'помощь':
            print('осмотреть, взять фонарь, использовать фонарь')
            print('ответить, пройти, инвентарь, предметы, выйти')

        elif command == 'осмотреть':
            print('В зале один страж.')
            print('На двери надпись: «Сколько стражей в зале?»')
            print('На полке лежит фонарь.')

        elif command == 'взять фонарь':
            if 'фонарь' in inventory:
                print('Фонарь уже у вас.')
            else:
                inventory.append('фонарь')
                print('Вы взяли фонарь.')

        elif command == 'использовать фонарь':
            if 'фонарь' not in inventory:
                print('Сначала возьмите фонарь.')
            elif guard_gone:
                print('Страж уже убежал.')
            else:
                guard_gone = True
                print('Вы включили фонарь. Страж убежал.')

        elif command == 'ответить':
            answer = input('Сколько стражей было в зале? ').strip()
            if answer == str(clues['Зал стража']):
                completed.add('загадка стража')
                print('Верно. Дверь готова открыться.')
            else:
                print('Неверный ответ.')

        elif command == 'пройти':
            if not guard_gone:
                print('Сначала отвлеките стража.')
            elif 'загадка стража' not in completed:
                print('Сначала ответьте на вопрос двери.')
            else:
                completed.add(rooms[1])
                print('Вы прошли в следующую комнату.')
                return True

        elif command == 'инвентарь':
            show_inventory()

        elif command == 'предметы':
            show_items()

        elif command == 'выйти':
            return False

        else:
            print('Неизвестная команда. Напишите «помощь».')


def bridge():
    print()
    print('Уровень 3. Мост')
    print('Перед вами сломанный мост.')
    print('На земле лежат верёвка и жетон.')
    print('На табличке написано: «Сколько комнат на карте?»')
    bridge_fixed = False

    while True:
        command = get_command()

        if command == 'помощь':
            print('осмотреть, взять верёвку, взять жетон')
            print('использовать верёвку, ответить, перейти')
            print('инвентарь, предметы, выйти')

        elif command == 'осмотреть':
            print('На карте:', ', '.join(rooms))
            print('Мост можно починить верёвкой.')
            print('Рядом лежит жетон.')

        elif command == 'взять верёвку':
            if 'верёвка' in inventory:
                print('Верёвка уже у вас.')
            else:
                inventory.append('верёвка')
                print('Вы взяли верёвку.')

        elif command == 'взять жетон':
            if 'жетон' in inventory:
                print('Жетон уже у вас.')
            else:
                inventory.append('жетон')
                print('Вы взяли жетон.')

        elif command == 'использовать верёвку':
            if 'верёвка' not in inventory:
                print('Сначала возьмите верёвку.')
            elif bridge_fixed:
                print('Мост уже починен.')
            else:
                bridge_fixed = True
                print('Вы привязали верёвку. Теперь мост безопасен.')

        elif command == 'ответить':
            answer = input('Сколько комнат на карте? ').strip()
            if answer == str(clues['Мост']):
                completed.add('загадка моста')
                print('Верно. Табличка погасла.')
            else:
                print('Неверный ответ.')

        elif command == 'перейти':
            if 'карта' not in inventory:
                print('Без карты нельзя проверить число комнат.')
            elif not bridge_fixed:
                print('Мост ещё сломан.')
            elif 'загадка моста' not in completed:
                print('Ответьте на вопрос таблички.')
            elif 'жетон' not in inventory:
                print('Возьмите жетон: он понадобится у выхода.')
            else:
                completed.add(rooms[2])
                print('Вы перешли мост.')
                return True

        elif command == 'инвентарь':
            show_inventory()

        elif command == 'предметы':
            show_items()

        elif command == 'выйти':
            return False

        else:
            print('Неизвестная команда. Напишите «помощь».')


def exit_room():
    print()
    print('Уровень 4. Выход')
    print('Перед вами дверь с кодом из трёх цифр.')
    print('Цифры спрятаны в заданиях первых трёх комнат.')

    while True:
        command = get_command()

        if command == 'помощь':
            print('осмотреть, ввести код, инвентарь, предметы, выйти')

        elif command == 'осмотреть':
            print('Первая цифра: число красных книг.')
            print('Вторая цифра: число стражей.')
            print('Третья цифра написана на жетоне.')

        elif command == 'ввести код':
            if 'жетон' not in inventory:
                print('Сначала найдите жетон.')
                continue
            code = input('Трёхзначный код: ').strip()
            correct = ''.join(str(clues[room]) for room in rooms[:3])
            if code == correct:
                completed.add(rooms[3])
                print('Дверь открылась. Вы выбрались из замка!')
                print('Пройдено комнат:', len(completed & set(rooms)))
                return True
            print('Код неверный. Проверьте подсказки.')

        elif command == 'инвентарь':
            show_inventory()

        elif command == 'предметы':
            show_items()

        elif command == 'выйти':
            return False

        else:
            print('Неизвестная команда. Напишите «помощь».')


def main():
    print('Побег из замка')
    print('Пройдите четыре комнаты и откройте выход.')
    for level in (library, guard_hall, bridge, exit_room):
        if not level():
            print('Игра окончена.')
            return
    print('Победа!')


if __name__ == '__main__':
    main()
