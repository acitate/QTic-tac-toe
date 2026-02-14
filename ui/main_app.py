from PySide6.QtWidgets import QMainWindow
from ui.ui_mainwindow import Ui_QTicTacToe
from game.game_state import GameState
from ai.ai_player import AiPlayer
from time import sleep


class MainApp(QMainWindow):
    def __init__(self):
        super(MainApp, self).__init__()
        self.ui = Ui_QTicTacToe()
        self.ui.setupUi(self)

        self.game_state = GameState()
        self.ai_player = AiPlayer(self.ui.ai.currentText())
        self.mode = self.ui.mode.currentText()
        self.buttons = [
            [self.ui.cell_0_0, self.ui.cell_0_1, self.ui.cell_0_2],
            [self.ui.cell_1_0, self.ui.cell_1_1, self.ui.cell_1_2],
            [self.ui.cell_2_0, self.ui.cell_2_1, self.ui.cell_2_2]
        ]
        self.ui.ai.hide()

        self.setup_signals()
        self.update_ui_board()


    def setup_signals(self):
        self.ui.quit.clicked.connect(self.close)
        self.ui.new_game.clicked.connect(self.reset_game)
        self.ui.mode.currentTextChanged.connect(self.set_mode)
        
        for row in range(3):
            for col in range(3):
                btn = self.buttons[row][col]
                btn.clicked.connect(lambda _, r=row, c=col: self.on_cell_clicked(r, c))


    def on_cell_clicked(self, row, col):
        if not self.game_state.make_move(row, col):
            return

        self.update_ui_board()

        if self.mode == "Player VS AI" and self.game_state.status.value == "Ongoing":
            self.perform_ai_move()


    def update_ui_board(self):
        for row in range(3):
            for col in range(3):
                value = self.game_state.get_board().get_cell(row, col)
                btn = self.buttons[row][col]
                btn.setText(value)

        self.ui.status.setText(self.game_state.status.value)


    def perform_ai_move(self):
        row, col = self.ai_player.request_move(self.game_state)
        sleep(1)
        if not self.game_state.make_move(row, col):
            return

        self.update_ui_board()


    def reset_game(self):
        self.game_state = GameState()
        self.update_ui_board()


    def set_mode(self):
        self.mode = self.ui.mode.currentText()

        if self.ui.ai.isHidden():
            self.ui.ai.show()
        else:
            self.ui.ai.hide()

        self.reset_game()
        print(f"Mode changed to {self.mode}")