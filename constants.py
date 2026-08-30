from enum import Enum, auto, IntEnum


class StatesOfCell(Enum):
    EMPTY = auto()
    CROSS = auto()
    NOUGHT = auto()


class IntConstants(IntEnum):
    SIZE_OF_BOARD = 3
    SIZE_PICTURE = 100
    SPASE_BETWEN_PICTURES = 1
    SPASE_OF_SCREEN_X = 89
    SPASE_OF_SCREEN_Y = 10


class ColorsConstants(Enum):
    TEXT_COLOR = (200, 230, 55)
    BACK_FILL_SCREEN = (50, 90, 190)


class Turns(Enum):
    PLAYER1 = auto()
    PLAYER2 = auto()


class Textures(Enum):
    X = "x"
    O = "o"
    EMPTY = "empty"
    PLAYER1 = "one_player_button"
    PLAYER2 = "two_players_button"


class StatesOfGame(Enum):
    MENU = auto()
    GAME2PL = auto()
    GAME1PL = auto()
    VICTORY = auto()
    DEFEAT = auto()
