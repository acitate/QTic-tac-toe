from PySide6.QtCore import Signal
from PySide6.QtWidgets import QWidget


class BoardArea(QWidget):
    """
    Expanding area that keeps its board child as a centered square.

    The main layout only ever resizes this widget, so the square sizing
    lives here: any change to the area's size (window resize, a combo box
    appearing, a status bar growing) refits the board and emits
    ``boardResized`` so the marks can be rescaled to match.
    """

    boardResized = Signal()

    def __init__(self, parent=None):
        super(BoardArea, self).__init__(parent)
        self.board = None

    def setBoard(self, board):
        self.board = board
        self.refitBoard()

    def refitBoard(self):
        if self.board is None:
            return

        side = max(0, min(self.width(), self.height()))
        self.board.setGeometry(
            (self.width() - side) // 2,
            (self.height() - side) // 2,
            side,
            side)
        self.boardResized.emit()

    def resizeEvent(self, event):
        super(BoardArea, self).resizeEvent(event)
        self.refitBoard()
