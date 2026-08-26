from constants import *


class Cell:
    def __init__(self):
        self.state = StatesOfCell.EMPTY
        self.is_frozen = False


class Board:
    def __init__(self):
        self.board = [
            [Cell() for _ in range(Constants.SIZE_OF_BOARD)]
            for _ in range(Constants.SIZE_OF_BOARD)
        ]

    def __iter__(self):
        return iter(self.board)

    def __getitem__(self, key):
        return self.board[key]


class Move:
    def __init__(self):
        self.turn = Turns.PLAYER1

    def pixel_to_index(self, x, y):
        x -= Constants.SPASE_OF_SCREEN_X
        y -= Constants.SPASE_OF_SCREEN_Y
        x //= Constants.SIZE_PICTURE
        y //= Constants.SIZE_PICTURE
        return x, y


class Game:
    def __init__(self):
        self.board = Board()
        self.move = Move()
        self.game_status = StatesOfGame.MENU

    def plase_XO(self, x, y):
        if self.board[x][y].is_frozen:
            return
        match self.move.turn:
            case Turns.PLAYER1:
                self.board[x][y].state = StatesOfCell.CROSS
                self.change_turn()
            case Turns.PLAYER2:
                self.board[x][y].state = StatesOfCell.NOUGHT
                self.change_turn()
        # self.board[x][y].is_frozen=True

    def froze_cell(self, x, y):
        self.board[x][y].is_frozen = True

    def change_turn(self):
        match self.move.turn:
            case Turns.PLAYER1:
                self.move.turn = Turns.PLAYER2
            case Turns.PLAYER2:
                self.move.turn = Turns.PLAYER1

    def get_vinner(self, player):

        for lst in self.board:
            if all(True if item.state == player else False for item in lst):
                return player

        for x in range(Constants.SIZE_OF_BOARD):
            l = []
            for y in range(Constants.SIZE_OF_BOARD):
                if self.board[y][x].state == player:
                    l.append(True)
                else:
                    l.append(False)
            if all(l):
                return player

        J = []
        L = []
        for x, y in [(0, 0), (1, 1), (2, 2)]:
            if self.board[x][y].state == player:
                L.append(True)
        for x, y in [(0, 2), (1, 1), (2, 0)]:
            if self.board[x][y].state == player:
                J.append(True)
        if len(J) == 3 or len(L) == 3:
            return player

        l = []
        for x in range(Constants.SIZE_OF_BOARD):
            for y in range(Constants.SIZE_OF_BOARD):
                if self.board[y][x].state != StatesOfCell.EMPTY:
                    l.append(None)
        if len(l) == 9:
            return False

    def thincs_after_game(self):
        match self.game_status:
            case StatesOfGame.MENU:
                self.board = Board()
                self.move = Move()
