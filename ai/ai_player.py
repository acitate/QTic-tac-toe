from game.game_state import GameState
import ai.random
import ai.minimax


class AiPlayer:
    def __init__(self, ai: str):
        self.ai = ai

    def request_move(self, game_state: GameState):
        if self.ai == "Random":
            return ai.random.get_move(game_state)
        elif self.ai == "Minimax":
            return ai.minimax.get_move(game_state)
