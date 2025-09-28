# labyrinth_game/constants.py
from typing import Dict, List, Optional, Tuple, Union, Any

ROOMS: Dict[str, Dict[str, Union[str, Dict[str, str], List[str], Optional[Tuple[str, str]]]]] = {
    'entrance': {
        'description': 'Вы в темном входе лабиринта...',
        'exits': {'north': 'hall', 'east': 'trap_room'},
        'items': ['torch'],
        'puzzle': None
    },
    'hall': {
        'description': 'Большой зал с эхом. По центру стоит пьедестал с запечатанным сундуком.',
        'exits': {'south': 'entrance', 'west': 'library', 'north': 'treasure_room'},
        'items': [],
        'puzzle': ('На пьедестале надпись: "Назовите число, которое идет после девяти". Введите ответ цифрой или словом.', '10')
    },
    'trap_room': {
          'description': 'Комната с хитрой плиточной поломкой. На стене видна надпись: "Осторожно — ловушка".',
          'exits': {'west': 'entrance'},
          'items': ['rusty key'],
          'puzzle': ('Система плит активна. Чтобы пройти, назовите слово "шаг" три раза подряд (введите "шаг шаг шаг")', 'шаг шаг шаг')
    },
    'library': {
          'description': 'Пыльная библиотека. На полках старые свитки. Где-то здесь может быть ключ от сокровищницы.',
          'exits': {'east': 'hall', 'north': 'armory', 'west': 'garden'},
          'items': ['ancient book'],
          'puzzle': ('В одном свитке загадка: "Что растет, когда его съедают?" (ответ одно слово)', 'огонь')
    },
        'armory': {
          'description': 'Старая оружейная комната. На стене висит меч, рядом — небольшая бронзовая шкатулка.',
          'exits': {'south': 'library'},
          'items': ['sword', 'bronze box'],
          'puzzle': None
    },
    'treasure_room': {
          'description': 'Комната, на столе большой сундук. Дверь заперта — нужен особый ключ.',
          'exits': {'south': 'hall'},
          'items': ['treasure chest'],
          'puzzle': ('Дверь защищена кодом. Введите код (подсказка: это число пятикратного шага, 2*5= ? )', '10')
    },
    'garden': {
        'description': 'Заброшенный внутренний сад лабиринта. Здесь растут странные светящиеся цветы и журчит небольшой фонтан.',
        'exits': {'east': 'library', 'north': 'secret_chamber'},
        'items': ['glowing flower', 'fountain water'],
        'puzzle': ('У фонтана написано: "Скажи волшебное слово природы" (подсказка: то, что дает жизнь всему живому)', 'вода')
    },
    'secret_chamber': {
        'description': 'Тайная комната за скрытой дверью. Стены украшены древними рунами, в центре стоит алтарь с магическим кристаллом.',
        'exits': {'south': 'garden'},
        'items': ['magic crystal', 'ancient runes'],
        'puzzle': ('Алтарь просит принести жертву знаний. Сколько букв в слове "лабиринт"?', '8')
    }
}

COMMANDS = {
    "go <direction>": "перейти в направлении (north/south/east/west)",
    "look": "осмотреть текущую комнату",
    "take <item>": "поднять предмет",
    "use <item>": "использовать предмет из инвентаря", 
    "inventory": "показать инвентарь",
    "solve": "попытаться решить загадку в комнате",
    "quit": "выйти из игры",
    "help": "показать это сообщение"
}