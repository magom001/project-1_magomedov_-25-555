# labyrinth_game/constants.py
from typing import Dict, List, Optional, Tuple, Union, Any

# Game mechanics constants
HELP_COMMAND_WIDTH = 16  # Width for command alignment in help display

# Pseudo-random number generation constants
PSEUDO_RANDOM_SEED_MULTIPLIER = 12.9898  # Multiplier for sine input
PSEUDO_RANDOM_SCALE_FACTOR = 43758.5453  # Scale factor for value distribution

# Random events constants
RANDOM_EVENT_PROBABILITY_RANGE = 10  # Range for event probability (0-9)
RANDOM_EVENT_TRIGGER_VALUE = 0      # Value that triggers an event
RANDOM_EVENT_TYPE_RANGE = 3         # Number of different event types (0-2)
RANDOM_EVENT_SEED_OFFSET = 5        # Offset for event type generation

# Event type identifiers
EVENT_TYPE_FIND_COIN = 0    # Player finds a coin
EVENT_TYPE_SCARE = 1        # Player gets scared
EVENT_TYPE_TRIGGER_TRAP = 2 # Trap is triggered

# Trap mechanics constants
TRAP_DAMAGE_RANGE = 10           # Range for damage calculation (0-9)
TRAP_DEATH_THRESHOLD = 3         # Values below this cause death
TRAP_DAMAGE_SEED_OFFSET = 1      # Offset for damage calculation

# Direction constants
DIRECTION_NORTH = 'north'
DIRECTION_SOUTH = 'south'
DIRECTION_EAST = 'east'
DIRECTION_WEST = 'west'

# Set of all valid direction commands
DIRECTION_COMMANDS = {DIRECTION_NORTH, DIRECTION_SOUTH, DIRECTION_EAST, DIRECTION_WEST}

ROOMS: Dict[str, Dict[str, Union[str, Dict[str, str], List[str], Optional[Tuple[str, str]]]]] = {
    'entrance': {
        'description': 'Вы в темном входе лабиринта...',
        'exits': {DIRECTION_NORTH: 'hall', DIRECTION_EAST: 'trap_room'},
        'items': ['torch'],
        'puzzle': None
    },
    'hall': {
        'description': 'Большой зал с эхом. По центру стоит пьедестал с запечатанным сундуком.',
        'exits': {DIRECTION_SOUTH: 'entrance', DIRECTION_WEST: 'library', DIRECTION_NORTH: 'treasure_room'},
        'items': [],
        'puzzle': ('На пьедестале надпись: "Назовите число, которое идет после девяти". Введите ответ цифрой или словом.', ['10', 'десять', 'ten'])
    },
    'trap_room': {
          'description': 'Комната с хитрой плиточной поломкой. На стене видна надпись: "Осторожно — ловушка".',
          'exits': {DIRECTION_WEST: 'entrance'},
          'items': ['rusty key'],
          'puzzle': ('Система плит активна. Чтобы пройти, назовите слово "шаг" три раза подряд (введите "шаг шаг шаг")', ['шаг шаг шаг'])
    },
    'library': {
          'description': 'Пыльная библиотека. На полках старые свитки. Где-то здесь может быть ключ от сокровищницы.',
          'exits': {DIRECTION_EAST: 'hall', DIRECTION_NORTH: 'armory', DIRECTION_WEST: 'garden'},
          'items': ['ancient book'],
          'puzzle': ('В одном свитке загадка: "Что растет, когда его съедают?" (ответ одно слово)', ['огонь', 'пламя'])
    },
        'armory': {
          'description': 'Старая оружейная комната. На стене висит меч, рядом — небольшая бронзовая шкатулка.',
          'exits': {DIRECTION_SOUTH: 'library'},
          'items': ['sword', 'bronze box'],
          'puzzle': None
    },
    'treasure_room': {
          'description': 'Комната, на столе большой сундук. Дверь заперта — нужен особый ключ.',
          'exits': {DIRECTION_SOUTH: 'hall'},
          'items': ['treasure chest'],
          'puzzle': ('Дверь защищена кодом. Введите код (подсказка: это число пятикратного шага, 2*5= ? )', ['10', 'десять', 'ten'])
    },
    'garden': {
        'description': 'Заброшенный внутренний сад лабиринта. Здесь растут странные светящиеся цветы и журчит небольшой фонтан.',
        'exits': {DIRECTION_EAST: 'library', DIRECTION_NORTH: 'secret_chamber'},
        'items': ['glowing flower', 'fountain water'],
        'puzzle': ('У фонтана написано: "Скажи волшебное слово природы" (подсказка: то, что дает жизнь всему живому)', ['вода', 'h2o'])
    },
    'secret_chamber': {
        'description': 'Тайная комната за скрытой дверью. Стены украшены древними рунами, в центре стоит алтарь с магическим кристаллом.',
        'exits': {DIRECTION_SOUTH: 'garden'},
        'items': ['magic crystal', 'ancient runes'],
        'puzzle': ('Алтарь просит принести жертву знаний. Сколько букв в слове "лабиринт"?', ['8', 'восемь', 'eight'])
    }
}

COMMANDS = {
    "go <direction>": f"перейти в направлении ({DIRECTION_NORTH}/{DIRECTION_SOUTH}/{DIRECTION_EAST}/{DIRECTION_WEST})",
    "look": "осмотреть текущую комнату",
    "take <item>": "поднять предмет",
    "use <item>": "использовать предмет из инвентаря", 
    "inventory": "показать инвентарь",
    "solve": "попытаться решить загадку в комнате",
    "quit": "выйти из игры",
    "help": "показать это сообщение"
}