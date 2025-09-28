# labyrinth_game/utils.py
import math
from typing import Any, Dict

from .constants import (
    EVENT_TYPE_FIND_COIN,
    EVENT_TYPE_SCARE,
    EVENT_TYPE_TRIGGER_TRAP,
    HELP_COMMAND_WIDTH,
    PSEUDO_RANDOM_SCALE_FACTOR,
    PSEUDO_RANDOM_SEED_MULTIPLIER,
    RANDOM_EVENT_PROBABILITY_RANGE,
    RANDOM_EVENT_SEED_OFFSET,
    RANDOM_EVENT_TRIGGER_VALUE,
    RANDOM_EVENT_TYPE_RANGE,
    ROOMS,
    TRAP_DAMAGE_RANGE,
    TRAP_DAMAGE_SEED_OFFSET,
    TRAP_DEATH_THRESHOLD,
)


def increment_steps_taken(game_state: Dict[str, Any]) -> None:
    """
    Увеличивает счетчик шагов игрока на 1.
    
    Args:
        game_state (Dict[str, Any]): Словарь состояния игры
    """
    game_state['steps_taken'] += 1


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
    
    question, valid_answers = room_data['puzzle']
    
    print(question)
    
    user_answer = input("Ваш ответ: ").strip().lower()
    
    normalized_answers = [answer.lower() for answer in valid_answers]
    
    if user_answer in normalized_answers:
        print("Правильно! Загадка решена!")
        
        room_data['puzzle'] = None
        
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
        puzzle, valid_codes = room_data['puzzle']
        print("Сундук заперт. Попробовать ввести код? (да/нет)")
        response = input().strip().lower()
    
        if response in ['да', 'yes']:
            print(puzzle)
            code = input("Введите код: ").strip().lower()
            
            normalized_codes = [c.lower() for c in valid_codes]
            
            if code in normalized_codes:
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
        print(f"  {command:<{HELP_COMMAND_WIDTH}} - {description}") 

def pseudo_random(seed: int, modulo: int) -> int:
    """
    Генерирует псевдослучайное число на основе синуса.
    
    Args:
        seed (int): Начальное значение (например, количество шагов)
        modulo (int): Модуль для определения диапазона результата
        
    Returns:
        int: Псевдослучайное число в диапазоне [0, modulo)
    """
    sin_value = math.sin(seed * PSEUDO_RANDOM_SEED_MULTIPLIER)
    
    scaled_value = sin_value * PSEUDO_RANDOM_SCALE_FACTOR
    
    fractional_part = scaled_value - math.floor(scaled_value)
    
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
    
    if inventory:
        random_index = pseudo_random(steps, len(inventory))
        lost_item = inventory.pop(random_index)
        print(f"В панике вы роняете {lost_item} и теряете его!")
    else:
        damage_roll = pseudo_random(steps + TRAP_DAMAGE_SEED_OFFSET, TRAP_DAMAGE_RANGE)
        
        if damage_roll < TRAP_DEATH_THRESHOLD:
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
    
    event_chance = pseudo_random(steps, RANDOM_EVENT_PROBABILITY_RANGE)
    
    if event_chance == RANDOM_EVENT_TRIGGER_VALUE:
        event_type = pseudo_random(steps + RANDOM_EVENT_SEED_OFFSET, 
                                   RANDOM_EVENT_TYPE_RANGE)
        
        if event_type == EVENT_TYPE_FIND_COIN:
            print("\nВы замечаете что-то блестящее на полу...")
            print("Это монетка! Кто-то должно быть уронил ее здесь.")
            room_data = ROOMS[current_room]
            if 'coin' not in room_data['items']:
                room_data['items'].append('coin')
            
        elif event_type == EVENT_TYPE_SCARE:
            print("\nВы слышите тихий шорох в темноте...")
            print("Что-то движется в тенях!")
            
            if 'sword' in inventory:
                print("Вы достаете меч и размахиваете им.")
                print("Существо, испугавшись, убегает прочь.")
            else:
                print("Вы замираете от страха, но звук стихает.")
            
        elif event_type == EVENT_TYPE_TRIGGER_TRAP:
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
