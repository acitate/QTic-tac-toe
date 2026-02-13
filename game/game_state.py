from game.board import Board
from game.rules import *
from enum import Enum


class GameResult(Enum):
    ONGOING = "Ongoing"
    DRAW = "Draw"
    X_WINS = 'X'
    O_WINS = 'O'


class GameState:
    def __init__(self):
        self.board = Board()
        self.current_player = 'X'
        self.status = GameResult.ONGOING


    def make_move(self, row, col):
        if self.status != GameResult.ONGOING:
            return False  # Game over
        if not self.board.is_empty(row, col):
            return False  # Invalid move

        self.board.place_mark(row, col, self.current_player)
        self.status = GameResult(evaluate_board(self.board))

        if self.status == GameResult.ONGOING:
            self.current_player = 'O' if self.current_player == 'X' else 'X'

        return self.status


    def get_board(self):
        return self.board.copy()


    def reset(self):
        self.__init__()