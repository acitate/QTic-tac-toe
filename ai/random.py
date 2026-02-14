from random import choice
from game.game_state import GameState


def get_move(game_state: GameState):
    return choice(game_state.board.get_empty_cells())
