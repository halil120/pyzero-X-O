from game_logic import *
from pgzero.builtins import Actor
from constants import *

WIDTH = 480
HEIGHT = 320
TITLE = "tic-tac-toe"


class Menu:
    def __init__(self):
        self.one_pl_actor = Actor(Textures.PLAYER1.value)
        self.two_pl_actor = Actor(Textures.PLAYER2.value)
        self.one_pl_actor.pos = (240, 80)
        self.two_pl_actor.pos = (240, 200)

    def draw_actors(self):
        match game.game_status:
            case StatesOfGame.MENU:
                self.one_pl_actor.draw()
                self.two_pl_actor.draw()

    def when_prest(self, x, y):
        if self.two_pl_actor.collidepoint((x, y)):
            game.game_status = StatesOfGame.GAME2PL
        elif self.one_pl_actor.collidepoint((x, y)):
            game.game_status = StatesOfGame.GAME1PL


game = Game()
menu = Menu()


def draw():
    screen.clear()
    backfront(screen)


def update():
    match game.game_status:
        case StatesOfGame.GAME1PL:
            if game.move.turn == Turns.PLAYER2:
                game.ai_move()
                if check_state_after_game():
                    game.change_turn()


def on_mouse_up(pos, button):
    x, y = pos
    match game.game_status:
        case StatesOfGame.MENU:
            menu.when_prest(x, y)
        case StatesOfGame.GAME2PL:
            ind_x, ind_y = game.move.pixel_to_index(x, y)
            is_turn = False
            if (
                0 <= ind_x < IntConstants.SIZE_OF_BOARD
                and 0 <= ind_y < IntConstants.SIZE_OF_BOARD
            ):
                is_turn = game.plase_XO(ind_x, ind_y)
                if is_turn:
                    game.froze_cell(ind_x, ind_y)
            if check_state_after_game():
                game.change_turn()

        case StatesOfGame.GAME1PL:

            if game.move.turn == Turns.PLAYER1:
                ind_x, ind_y = game.move.pixel_to_index(x, y)
                is_turn = False
                if (
                    0 <= ind_x < IntConstants.SIZE_OF_BOARD
                    and 0 <= ind_y < IntConstants.SIZE_OF_BOARD
                ):
                    is_turn = game.plase_XO(ind_x, ind_y)
                    if is_turn:
                        game.froze_cell(ind_x, ind_y)
                if check_state_after_game():
                    game.change_turn()

        case StatesOfGame.VICTORY | StatesOfGame.DEFEAT:
            if button:
                game.game_status = StatesOfGame.MENU
                game.thincs_after_game()


def draw_board(board, screen):
    x = IntConstants.SPASE_OF_SCREEN_X
    for row in board:
        y = IntConstants.SPASE_OF_SCREEN_Y
        for col in row:
            screen.blit(texture_give(col, game.move).value, (x, y))
            y += IntConstants.SIZE_PICTURE + IntConstants.SPASE_BETWEN_PICTURES
        x += IntConstants.SIZE_PICTURE + IntConstants.SPASE_BETWEN_PICTURES


def check_state_after_game():
    match game.get_vinner(StatesOfCell.NOUGHT):
        case StatesOfCell.NOUGHT:
            game.game_status = StatesOfGame.VICTORY
            return False
    match game.get_vinner(StatesOfCell.CROSS):
        case StatesOfCell.CROSS:
            game.game_status = StatesOfGame.VICTORY
            return False
    match game.is_draw():
        case True:
            game.game_status = StatesOfGame.DEFEAT
            return False
    return True


def texture_give(cell, turn):
    match cell.state:
        case StatesOfCell.CROSS | StatesOfCell.NOUGHT:
            if cell.is_frozen:
                match cell.state:
                    case StatesOfCell.NOUGHT:
                        return Textures.O
                    case StatesOfCell.CROSS:
                        return Textures.X
            else:
                match turn.turn:
                    case Turns.PLAYER1:
                        return Textures.X
                    case Turns.PLAYER2:
                        return Textures.O
        case _:
            return Textures.EMPTY


def backfront(screen):
    screen.fill(ColorsConstants.BACK_FILL_SCREEN.value)
    match game.game_status:
        case StatesOfGame.MENU:
            menu.draw_actors()
        case StatesOfGame.GAME2PL | StatesOfGame.GAME1PL:
            draw_board(game.board, screen)
        case StatesOfGame.VICTORY:
            match game.move.turn:
                case Turns.PLAYER1:
                    draw_board(game.board, screen)
                    screen.draw.text(
                        "X wins",
                        center=(240, 160),
                        fontsize=75,
                        color=ColorsConstants.TEXT_COLOR.value,
                    )
                case Turns.PLAYER2:
                    draw_board(game.board, screen)
                    screen.draw.text(
                        "O wins",
                        center=(240, 160),
                        fontsize=75,
                        color=ColorsConstants.TEXT_COLOR.value,
                    )

        case StatesOfGame.DEFEAT:
            draw_board(game.board, screen)
            screen.draw.text(
                "tie",
                center=(240, 160),
                fontsize=75,
                color=ColorsConstants.TEXT_COLOR.value,
            )
