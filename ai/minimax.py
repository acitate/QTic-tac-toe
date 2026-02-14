from game.game_state import GameState, GameResult
from game.rules import *

scores = {"DRAW": 0, "AI_WIN": 1, "PLAYER_WIN": -1}
    

def get_move(game_state: GameState):
    board = game_state.get_board()
    empty = board.get_empty_cells()
    AI_symbol = game_state.current_player
    player_symbol = 'X' if AI_symbol == 'O' else 'O'
    best_score = -999
    best_move = None

    for row, col in empty:
        board.place_mark(row, col, game_state.current_player)
        score = minimax(board, False, AI_symbol, player_symbol)
        board.remove_mark(row, col)

        if score > best_score:
            best_score = score
            best_move = (row, col)

    return best_move


def minimax(board, is_maximising: bool, AI_symbol, player_symbol):
    result = GameResult(evaluate_board(board))
    if result != GameResult.ONGOING:
        return relative_score_evaluation(AI_symbol, result)

    if is_maximising:
        best_score = -999
        empty = board.get_empty_cells()
        for row, col in empty:
            board.place_mark(row, col, AI_symbol)
            score = minimax(board, False, AI_symbol, player_symbol)
            board.remove_mark(row, col)
            best_score = max(score, best_score)

        return best_score

    else:
        best_score = 999
        empty = board.get_empty_cells()
        for row, col in empty:
            board.place_mark(row, col, player_symbol)
            score = minimax(board, True, AI_symbol, player_symbol)
            board.remove_mark(row, col)
            best_score = min(score, best_score)

        return best_score


def relative_score_evaluation(AI_symbol, game_result: GameResult):
    player_symbol = 'X' if AI_symbol == 'O' else 'O'

    if AI_symbol == game_result.value:
        return scores["AI_WIN"]
    elif player_symbol == game_result.value:
        return scores["PLAYER_WIN"]
    else:
        return scores["DRAW"]

