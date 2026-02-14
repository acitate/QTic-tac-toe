from game.board import Board


__WINNING_LINES = [
    [(0, 0), (0, 1), (0, 2)],  # row 0
    [(1, 0), (1, 1), (1, 2)],  # row 1
    [(2, 0), (2, 1), (2, 2)],  # row 2

    [(0, 0), (1, 0), (2, 0)],  # column 0
    [(0, 1), (1, 1), (2, 1)],  # column 1
    [(0, 2), (1, 2), (2, 2)],  # column 2

    [(0, 0), (1, 1), (2, 2)],  # diagonal
    [(0, 2), (1, 1), (2, 0)],  # diagonal
]


def get_winner(board: Board):
    """
    Check board and return winner. Returns None if no winner

    :param board: board to check
    :type board: Board
    """

    for line in __WINNING_LINES:
        a = board.get_cell(*line[0])
        b = board.get_cell(*line[1])
        c = board.get_cell(*line[2])
        if a is not None and a == b == c:
            return a

    return None


def is_draw(board: Board, winner):
    """
    Check if match is a draw

    :param board: board to check
    :type board: Board
    :param winner:
    """

    if winner is not None:
        return False
    elif len(board.get_empty_cells()) == 0:
        return True
    else:
        return False


def evaluate_board(board: Board):
    """
    Evaluate the situation of a board

    :param board: target board
    :type board: Board
    """

    winner = get_winner(board)
    if winner:
        return winner

    elif len(board.get_empty_cells()) == 0:
        return "Draw"

    else:
        return "Ongoing"
