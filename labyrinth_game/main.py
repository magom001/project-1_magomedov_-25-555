#!/usr/bin/env python3

from typing import Any, Dict

from .constants import COMMANDS
from .player_actions import move_player, show_inventory, take_item, use_item
from .utils import (
    attempt_open_treasure,
    describe_current_room,
    is_in_treasure_room,
    show_help,
    solve_puzzle,
)

game_state: Dict[str, Any] = {
    'player_inventory': [], # Инвентарь игрока
    'current_room': 'entrance', # Текущая комната
    'game_over': False, # Значения окончания игры
    'steps_taken': 0 # Количество шагов
}

DIRECTION_COMMANDS = {'north', 'south', 'east', 'west'}

def process_command(game_state: Dict[str, Any], command: str) -> None:
    """
    Обрабатывает команды пользователя.
    
    Args:
        game_state (Dict[str, Any]): Словарь состояния игры
        command (str): Введенная пользователем команда
    """
    parts = command.strip().lower().split()
    
    if not parts:
        print("Введите команду.")
        return
    
    cmd = parts[0]
    arg = parts[1] if len(parts) > 1 else ""
    
    # Поддержка односложных команд направления без go
    if cmd in DIRECTION_COMMANDS:
        move_player(game_state, cmd)
        return
    
    match cmd:
        case 'look':
            describe_current_room(game_state)
        
        case 'go':
            if arg:
                move_player(game_state, arg)
            else:
                print("Укажите направление (например, go north)")
        
        case 'take':
            if arg:
                item_name = ' '.join(parts[1:])
                take_item(game_state, item_name)
            else:
                print("Укажите предмет для взятия (например, take torch)")
        
        case 'use':
            if arg:
                item_name = ' '.join(parts[1:])
                
                if item_name == 'treasure chest' and is_in_treasure_room(game_state):
                    attempt_open_treasure(game_state)
                else:
                    use_item(game_state, item_name)
            else:
                print("Укажите предмет для использования (например, use torch)")
        
        case 'solve':
            if is_in_treasure_room(game_state):
                attempt_open_treasure(game_state)
            else:
                solve_puzzle(game_state)
        
        case 'inventory':
            show_inventory(game_state)
        
        case 'quit':
            game_state['game_over'] = True
            print("До свидания!")
        
        case 'help':
            show_help(COMMANDS)
        
        case _:
            print("Неизвестная команда. Введите 'help' для списка доступных команд.")


def main() -> None:
    print("Добро пожаловать в Лабиринт сокровищ!")
    
    describe_current_room(game_state)
    
    while not game_state['game_over']:
        command = input("\nВведите команду: ").strip()
        
        process_command(game_state, command)

if __name__ == "__main__":
    main()