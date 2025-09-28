# labyrinth_game/player_actions.py

from typing import Any, Dict

from .constants import ROOMS
from .utils import describe_current_room, increment_steps_taken, random_event


def get_input(prompt: str = "> ") -> str:
    """
    Получает ввод от пользователя.
    
    Args:
        prompt (str): Текст приглашения для ввода
        
    Returns:
        str: Введенная пользователем строка или "quit" при прерывании
    """
    try:
        return input(prompt).strip()
    except (KeyboardInterrupt, EOFError):
        print("\nВыход из игры.")
        return "quit"


def show_inventory(game_state: Dict[str, Any]) -> None:
    """
    Отображает содержимое инвентаря игрока.
    
    Args:
        game_state (dict): Словарь состояния игры, содержащий ключ 'player_inventory'
    """
    inventory = game_state['player_inventory']
    
    if inventory:
        print("Ваш инвентарь:", ", ".join(inventory))
    else:
        print("Ваш инвентарь пуст.")


def move_player(game_state: Dict[str, Any], direction: str) -> None:
    """
    Перемещает игрока в указанном направлении.
    
    Args:
        game_state (dict): Словарь состояния игры
        direction (str): Направление движения
    """
    current_room = game_state['current_room']
    room_data = ROOMS[current_room]
    
    if direction in room_data['exits']:
        next_room = room_data['exits'][direction]
        
        if next_room == 'treasure_room':
            inventory = game_state['player_inventory']
            
            if 'treasure_key' in inventory:
                print("Вы используете найденный ключ, " \
                "чтобы открыть путь в комнату сокровищ.")
                game_state['current_room'] = next_room
                increment_steps_taken(game_state)
                describe_current_room(game_state)
                
                random_event(game_state)
            else:
                print("Дверь заперта. Нужен ключ, чтобы пройти дальше.")
                return
        else:
            game_state['current_room'] = next_room
            increment_steps_taken(game_state)
            describe_current_room(game_state)
            
            random_event(game_state)
    else:
        print("Нельзя пойти в этом направлении.")


def take_item(game_state: Dict[str, Any], item_name: str) -> None:
    """
    Позволяет игроку взять предмет из текущей комнаты.
    
    Args:
        game_state (Dict[str, Any]): Словарь состояния игры
        item_name (str): Название предмета для взятия
    """
    current_room = game_state['current_room']
    room_data = ROOMS[current_room]
    
    if item_name in room_data['items']:
        game_state['player_inventory'].append(item_name)
        
        room_data['items'].remove(item_name)
        
        print(f"Вы подняли: {item_name}")
    else:
        print("Такого предмета здесь нет.")


def use_item(game_state: Dict[str, Any], item_name: str) -> None:
    """
    Позволяет игроку использовать предмет из инвентаря.
    
    Args:
        game_state (Dict[str, Any]): Словарь состояния игры
        item_name (str): Название предмета для использования
    """
    inventory = game_state['player_inventory']
    
    if item_name not in inventory:
        print("У вас нет такого предмета.")
        return
    
    match item_name:
        case 'torch':
            print("Стало светлее.")
        
        case 'sword':
            print("Вы чувствуете уверенность.")
        
        case 'bronze box':
            print("Вы открываете бронзовую шкатулку...")
            if 'rusty_key' not in inventory:
                game_state['player_inventory'].append('rusty_key')
                print("Внутри вы находите ржавый ключ!")
        
        case _:
            print("Вы не знаете, как использовать этот предмет.")
