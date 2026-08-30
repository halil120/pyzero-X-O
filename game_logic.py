from constants import *
from random import randint
from copy import deepcopy


class Cell:
    def __init__(self):
        self.state = StatesOfCell.EMPTY
        self.is_frozen = False


class Board:
    def __init__(self):
        self.board = [
            [Cell() for _ in range(IntConstants.SIZE_OF_BOARD)]
            for _ in range(IntConstants.SIZE_OF_BOARD)
        ]

    def __iter__(self):
        return iter(self.board)

    def __getitem__(self, key):
        return self.board[key]


class Move:
    def __init__(self):
        self.turn = Turns.PLAYER1

    def pixel_to_index(self, x, y):
        x -= IntConstants.SPASE_OF_SCREEN_X
        y -= IntConstants.SPASE_OF_SCREEN_Y
        x //= IntConstants.SIZE_PICTURE
        y //= IntConstants.SIZE_PICTURE
        return x, y


class Game:
    def __init__(self):
        self.board = Board()
        self.move = Move()
        self.game_status = StatesOfGame.MENU

    def plase_XO(self, x, y):
        if self.board[x][y].is_frozen:
            return False
        match self.move.turn:
            case Turns.PLAYER1:
                self.board[x][y].state = StatesOfCell.CROSS
            case Turns.PLAYER2:
                self.board[x][y].state = StatesOfCell.NOUGHT
        return True

    def froze_cell(self, x, y):
        self.board[x][y].is_frozen = True

    def change_turn(self):
        match self.move.turn:
            case Turns.PLAYER1:
                self.move.turn = Turns.PLAYER2
            case Turns.PLAYER2:
                self.move.turn = Turns.PLAYER1

    def get_vinner(self, player, expect_cord=False):

        board = self.board
        if expect_cord:
            ex, ey = expect_cord
            board = deepcopy(self.board)
            board[ex][ey].state = player

        for lst in board:
            if all(True if item.state == player else False for item in lst):
                return player

        for x in range(IntConstants.SIZE_OF_BOARD):
            l = []
            for y in range(IntConstants.SIZE_OF_BOARD):
                if board[y][x].state == player:
                    l.append(True)
                else:
                    l.append(False)
            if all(l):
                return player

        J = []
        L = []
        for x, y in [(0, 0), (1, 1), (2, 2)]:
            if board[x][y].state == player:
                L.append(True)
        for x, y in [(0, 2), (1, 1), (2, 0)]:
            if board[x][y].state == player:
                J.append(True)
        if len(J) == 3 or len(L) == 3:
            return player

    def is_draw(self):
        l = []
        for x in range(IntConstants.SIZE_OF_BOARD):
            for y in range(IntConstants.SIZE_OF_BOARD):
                if self.board[x][y].state != StatesOfCell.EMPTY:
                    l.append(None)
        if len(l) == 9:
            return True

    def thincs_after_game(self):
        match self.game_status:
            case StatesOfGame.MENU:
                self.board = Board()
                self.move = Move()

    def ai_move(self):
        empty_cells = list(
            filter(
                lambda i: isinstance(i, tuple),
                (
                    (
                        (row, col)
                        if self.board[row][col].state == StatesOfCell.EMPTY
                        else False
                    )
                    for col in range(IntConstants.SIZE_OF_BOARD)
                    for row in range(IntConstants.SIZE_OF_BOARD)
                ),
            )
        )
        for x, y in empty_cells:
            if (
                self.get_vinner(StatesOfCell.NOUGHT, (x, y)) == StatesOfCell.NOUGHT
                and not self.board[x][y].is_frozen
            ):
                self.plase_XO(x, y)
                self.froze_cell(x, y)
                return
        for x, y in empty_cells:
            if (
                self.get_vinner(StatesOfCell.CROSS, (x, y)) == StatesOfCell.CROSS
                and not self.board[x][y].is_frozen
            ):
                self.plase_XO(x, y)
                self.froze_cell(x, y)
                return
        x = randint(0, IntConstants.SIZE_OF_BOARD - 1)
        y = randint(0, IntConstants.SIZE_OF_BOARD - 1)
        while self.board[x][y].is_frozen:
            x = randint(0, IntConstants.SIZE_OF_BOARD - 1)
            y = randint(0, IntConstants.SIZE_OF_BOARD - 1)
        self.plase_XO(x, y)
        self.froze_cell(x, y)
        return
