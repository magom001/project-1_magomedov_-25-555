# labyrinth_game/utils.py
import math
from typing import Any, Dict

from .constants import ROOMS


def describe_current_room(game_state: Dict[str, Any]) -> None:
    """
    Описывает текущую комнату игрока.
    
    Args:
        game_state (dict): Словарь состояния игры, содержащий ключ 'current_room'
    """
    current_room_key = game_state['current_room']
    room_data = ROOMS[current_room_key]
    
    room_name = current_room_key.replace('_', ' ').upper()
    print(f"== {room_name} ==")
    
    print(room_data['description'])
    
    if room_data['items']:
        print("Заметные предметы:", ", ".join(room_data['items']))
    
    exits = list(room_data['exits'].keys())
    print("Выходы:", ", ".join(exits))
    
    if room_data['puzzle']:
        print("Кажется, здесь есть загадка (используйте команду solve).")


def solve_puzzle(game_state: Dict[str, Any]) -> None:
    """
    Решает загадку в текущей комнате.
    
    Args:
        game_state (Dict[str, Any]): Словарь состояния игры
    """
    current_room_key = game_state['current_room']
    room_data = ROOMS[current_room_key]
    
    if not room_data['puzzle']:
        print("Загадок здесь нет.")
        return
    
    question, correct_answer = room_data['puzzle']
    
    print(question)
    
    user_answer = input("Ваш ответ: ").strip().lower()
    
    # Создаем список возможных правильных ответов (основной + альтернативные)
    valid_answers = [correct_answer.lower()]
    
    # Добавляем альтернативные варианты для ответа '10'
    if correct_answer.lower() == '10':
        valid_answers.extend(['десять', 'ten'])
    
    # Проверяем, есть ли пользовательский ответ в списке правильных
    if user_answer in valid_answers:
        print("Правильно! Загадка решена!")
        
        room_data['puzzle'] = None
        
        # Обновленная система наград в зависимости от комнаты
        reward_map = {
            'hall': 'treasure_key',
            'library': 'rusty_key',
            'trap_room': 'escape_rope',
            'treasure_room': 'magic_gem',
            'garden': 'life_potion',
            'secret_chamber': 'ancient_artifact'
        }
        
        if current_room_key in reward_map:
            reward = reward_map[current_room_key]
            if reward not in game_state['player_inventory']:
                game_state['player_inventory'].append(reward)
                print(f"За решение загадки вы получаете: {reward}")
    else:
        print("Неверно. Попробуйте снова.")
        
        # Если игрок дает неверный ответ в trap_room, вызываем ловушку
        if current_room_key == 'trap_room':
            print("Неправильный ответ активирует защитную систему комнаты!")
            trigger_trap(game_state)


def attempt_open_treasure(game_state: Dict[str, Any]) -> None:
    """
    Попытка открыть сундук с сокровищами.
    
    Args:
        game_state (Dict[str, Any]): Словарь состояния игры
    """
    current_room_key = game_state['current_room']
    room_data = ROOMS[current_room_key]
    
    if 'treasure chest' not in room_data['items']:
        print("Сундук уже открыт или отсутствует.")
        return
    
    inventory = game_state['player_inventory']
    
    if 'treasure_key' in inventory or 'rusty key' in inventory:
        key_name = 'treasure_key' if 'treasure_key' in inventory else 'rusty key'
        print(f"Вы применяете {key_name}, и замок щёлкает. Сундук открыт!")
        
        room_data['items'].remove('treasure chest')
        
        print("В сундуке сокровище! Вы победили!")
        game_state['game_over'] = True
        return
    
    if room_data['puzzle']:
        puzzle, correct_code = room_data['puzzle']
        print("Сундук заперт. Попробовать ввести код? (да/нет)")
        response = input().strip().lower()
    
        if response in ['да', 'yes']:
            print(puzzle)
            code = input("Введите код: ").strip()
            
            if code == correct_code:
                    print("Код верен! Сундук открывается!")
                    
                    room_data['items'].remove('treasure chest')
                    
                    print("В сундуке сокровище! Вы победили!")
                    game_state['game_over'] = True
            else:
                    print("Неверный код. Сундук остается заперт.")
        else:
            print("Вы отступаете от сундука.")

def show_help(commands):
    """
    Отображает список доступных команд.
    
    Args:
        commands (dict): Словарь команд и их описаний
    """
    print("\nДоступные команды:")
    for command, description in commands.items():
        print(f"  {command:<16} - {description}") 

def pseudo_random(seed: int, modulo: int) -> int:
    """
    Генерирует псевдослучайное число на основе синуса.
    
    Args:
        seed (int): Начальное значение (например, количество шагов)
        modulo (int): Модуль для определения диапазона результата
        
    Returns:
        int: Псевдослучайное число в диапазоне [0, modulo)
    """
    # Берем синус от seed, умноженного на большое число с дробной частью
    sin_value = math.sin(seed * 12.9898)
    
    # Умножаем на другое большое число для "размазывания" значений
    scaled_value = sin_value * 43758.5453
    
    # Получаем дробную часть
    fractional_part = scaled_value - math.floor(scaled_value)
    
    # Приводим к нужному диапазону и возвращаем целое число
    return int(fractional_part * modulo)


def trigger_trap(game_state: Dict[str, Any]) -> None:
    """
    Имитирует срабатывание ловушки с негативными последствиями для игрока.
    
    Args:
        game_state (Dict[str, Any]): Словарь состояния игры
    """
    print("Ловушка активирована! Пол стал дрожать...")
    
    inventory = game_state['player_inventory']
    steps = game_state['steps_taken']
    
    # Проверяем, есть ли предметы в инвентаре
    if inventory:
        # Выбираем случайный предмет для удаления
        random_index = pseudo_random(steps, len(inventory))
        lost_item = inventory.pop(random_index)
        print(f"В панике вы роняете {lost_item} и теряете его!")
    else:
        # Если инвентарь пуст, игрок получает "урон"
        damage_roll = pseudo_random(steps + 1, 10)  # Генерируем число от 0 до 9
        
        if damage_roll < 3:  # Если число меньше 3 - игра заканчивается
            print("Ловушка оказалась смертельной! Вы погибли...")
            print("ПОРАЖЕНИЕ!")
            game_state['game_over'] = True
        else:
            print("Вам повезло! Вы чудом избегли серьезных повреждений.")
            print("Но будьте осторожнее в будущем...")


def random_event(game_state: Dict[str, Any]) -> None:
    """
    Генерирует случайные события во время перемещения игрока.
    
    Args:
        game_state (Dict[str, Any]): Словарь состояния игры
    """
    steps = game_state['steps_taken']
    current_room = game_state['current_room']
    inventory = game_state['player_inventory']
    
    # Определяем, произойдет ли событие (низкая вероятность)
    event_chance = pseudo_random(steps, 10)
    
    if event_chance == 0:  # Событие происходит только если результат равен 0
        # Выбираем тип события
        event_type = pseudo_random(steps + 5, 3)  # От 0 до 2
        
        if event_type == 0:  # Сценарий 1: Находка
            print("\nВы замечаете что-то блестящее на полу...")
            print("Это монетка! Кто-то должно быть уронил ее здесь.")
            # Добавляем монетку в текущую комнату
            room_data = ROOMS[current_room]
            if 'coin' not in room_data['items']:
                room_data['items'].append('coin')
            
        elif event_type == 1:  # Сценарий 2: Испуг
            print("\nВы слышите тихий шорох в темноте...")
            print("Что-то движется в тенях!")
            
            if 'sword' in inventory:
                print("Вы достаете меч и размахиваете им.")
                print("Существо, испугавшись, убегает прочь.")
            else:
                print("Вы замираете от страха, но звук стихает.")
            
        elif event_type == 2:  # Сценарий 3: Срабатывание ловушки
            # Проверяем условия для срабатывания ловушки
            if current_room == 'trap_room' and 'torch' not in inventory:
                print("\nВ темноте вы не заметили подозрительную плитку на полу...")
                print("КЛИК! Вы наступили на ловушку!")
                trigger_trap(game_state)


def is_in_treasure_room(game_state: Dict[str, Any]) -> bool:
    """
    Проверяет, находится ли игрок в комнате с сокровищами.
    
    Args:
        game_state (Dict[str, Any]): Словарь состояния игры

    Returns:
        bool: True, если игрок в комнате с сокровищами, иначе False
    """
    return game_state['current_room'] == 'treasure_room'
