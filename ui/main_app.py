from PySide6.QtCore import QSize
from PySide6.QtGui import QFont
from PySide6.QtWidgets import QMainWindow
from ui.ui_mainwindow import Ui_QTicTacToe
from game.game_state import GameState
from ai.ai_player import AiPlayer


class MainApp(QMainWindow):
    def __init__(self):
        super(MainApp, self).__init__()
        self.ui = Ui_QTicTacToe()
        self.ui.setupUi(self)

        self.game_state = GameState()  # Initilaize new match
        self.ai_player = AiPlayer(
            self.ui.ai.currentText())  # Create new AI player
        # Get game mode. default: 'Player VS Player'
        self.mode = self.ui.mode.currentText()

        self.buttons = [
            [self.ui.cell_0_0, self.ui.cell_0_1, self.ui.cell_0_2],
            [self.ui.cell_1_0, self.ui.cell_1_1, self.ui.cell_1_2],
            [self.ui.cell_2_0, self.ui.cell_2_1, self.ui.cell_2_2]
        ]

        # Keep a copy of the base font so cell text can be rescaled
        # proportionally to the board size.
        self.base_font = QFont(self.ui.cell_0_0.font())

        self.setup_signals()
        # The board area refits the board whenever the window changes shape,
        # including when the AI row appears without a window resize.
        self.ui.gridLayoutWidget.boardResized.connect(self.scale_cell_font)
        self.update_ui_board()

    def setup_signals(self):
        # Connect quit button to close the app
        self.ui.quit.clicked.connect(self.close)
        # Connect New game button to game reset
        self.ui.new_game.clicked.connect(self.reset_game)
        # Connect mode combo box to game mode changer
        self.ui.mode.currentTextChanged.connect(self.set_mode)
        self.ui.ai.currentTextChanged.connect(self.set_ai)

        for row in range(3):
            for col in range(3):
                btn = self.buttons[row][col]
                btn.clicked.connect(
                    lambda _,
                    r=row,
                    c=col: self.on_cell_clicked(
                        r,
                        c))

    def on_cell_clicked(self, row, col):
        """
        Coordinates game actions with GUI changes.

        :param row: Horizontal index of the button clicked
        :param col: Vertical index of the button clicked
        """

        if not self.game_state.make_move(row, col):
            return

        self.update_ui_board()

        # Check status and perform AI's turn
        if self.mode == "Player VS AI" and self.game_state.status.value == "Ongoing":
            self.perform_ai_move()

    def update_ui_board(self):
        """
        Updates the GUI.
        """

        for row in range(3):  # Update each of the 9 buttons
            for col in range(3):
                value = self.game_state.get_board().get_cell(row, col)
                btn = self.buttons[row][col]
                btn.setText(value)

        self.ui.status.setText(self.game_state.status.value)

    def perform_ai_move(self):
        """
        Coordinates AI decisions with game state and GUI.
        """

        row, col = self.ai_player.request_move(self.game_state)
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
            self.ui.label_3.show()
        else:
            self.ui.ai.hide()
            self.ui.label_3.hide()

        self.reset_game()
        print(f"Mode changed to {self.mode}")

    def set_ai(self):
        self.ai_player = AiPlayer(self.ui.ai.currentText())

        self.reset_game()
        print(f"AI set to {self.ui.ai.currentText()}")

    def showEvent(self, event):
        """
        Marks are only measurable once the window has a real size.
        """

        super(MainApp, self).showEvent(event)
        self.scale_cell_font()

    def resizeEvent(self, event):
        """
        Keeps the cell text proportional to the board it sits in.
        """

        super(MainApp, self).resizeEvent(event)
        self.scale_cell_font()

    def scale_cell_font(self):
        """
        Rescales the X/O font to roughly half the cell height.

        The mark is painted at the cell's size, so a fixed point size
        would overflow on a small window and look lost on a large one.
        """

        cell = self.ui.cell_0_0
        if cell.height() <= 0:
            return

        # A mark drawn at this point size fills the cell without clipping;
        # cell height is in pixels, so convert back to points for the font.
        points = cell.height() * 0.42 * 72.0 / self.logicalDpiY()

        font = QFont(self.base_font)
        font.setPointSize(max(8, int(round(points))))
        for row in self.buttons:
            for btn in row:
                btn.setFont(font)
