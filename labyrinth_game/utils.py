# labyrinth_game/utils.py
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
    
    if user_answer == correct_answer.lower():
        print("Правильно! Загадка решена!")
        
        room_data['puzzle'] = None
        
        reward_map = {
            'hall': 'treasure_key',
            'trap_room': 'escape_rope',
            'library': 'wisdom_scroll',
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

def show_help():
    print("\nДоступные команды:")
    print("  go <direction>  - перейти в направлении (north/south/east/west)")
    print("  look            - осмотреть текущую комнату")
    print("  take <item>     - поднять предмет")
    print("  use <item>      - использовать предмет из инвентаря")
    print("  inventory       - показать инвентарь")
    print("  solve           - попытаться решить загадку в комнате")
    print("  quit            - выйти из игры")
    print("  help            - показать это сообщение") 

def is_in_treasure_room(game_state: Dict[str, Any]) -> bool:
    """
    Проверяет, находится ли игрок в комнате с сокровищами.
    
    Args:
        game_state (Dict[str, Any]): Словарь состояния игры

    Returns:
        bool: True, если игрок в комнате с сокровищами, иначе False
    """
    return game_state['current_room'] == 'treasure_room'
