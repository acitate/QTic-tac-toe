from game.board import Board
from game import rules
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
        """
        Reject move if invalid, place mark on board, evaluate board using rules and update status of match.

        :param row: horizontal index of target cell
        :param col: vertical index of target cell
        """

        if self.status != GameResult.ONGOING:
            return False  # Game over
        if not self.board.is_empty(row, col):
            return False  # Invalid move

        self.board.place_mark(row, col, self.current_player)
        self.status = GameResult(
            rules.evaluate_board(
                self.board))  # Update game status

        if self.status == GameResult.ONGOING:
            self.current_player = 'O' if self.current_player == 'X' else 'X'  # Update current player

        return self.status

    def get_board(self):
        """
        Return a copy of game's board
        """

        return self.board.copy()

    def reset(self):
        self.__init__()
