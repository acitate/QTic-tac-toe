# -*- coding: utf-8 -*-

##########################################################################
# Form generated from reading UI file 'ticujeWzV.ui'
##
# Created by: Qt User Interface Compiler version 6.9.3
##
# WARNING! All changes made in this file will be lost when recompiling UI file!
##########################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
                            QMetaObject, QObject, QPoint, QRect,
                            QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
                           QFont, QFontDatabase, QGradient, QIcon,
                           QImage, QKeySequence, QLinearGradient, QPainter,
                           QPalette, QPixmap, QRadialGradient, QTransform)
from ui.board_area import BoardArea
from PySide6.QtWidgets import (QApplication, QComboBox, QGridLayout,
                               QHBoxLayout, QLabel, QLayout, QMainWindow,
                               QPushButton, QSizePolicy, QStatusBar,
                               QVBoxLayout, QWidget)


class Ui_QTicTacToe(object):
    def setupUi(self, QTicTacToe):
        if not QTicTacToe.objectName():
            QTicTacToe.setObjectName(u"QTicTacToe")
        QTicTacToe.resize(352, 487)
        QTicTacToe.setMinimumSize(QSize(240, 320))
        self.centralwidget = QWidget(QTicTacToe)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralLayout = QVBoxLayout(self.centralwidget)
        self.centralLayout.setObjectName(u"centralLayout")
        self.centralLayout.setContentsMargins(12, 12, 12, 12)
        self.centralLayout.setSpacing(10)

        # "Game mode" label + mode combo box, centered as a row.
        self.label_2 = QLabel(self.centralwidget)
        self.label_2.setObjectName(u"label_2")
        self.modeRow = QHBoxLayout()
        self.modeRow.setObjectName(u"modeRow")
        self.modeRow.addWidget(self.label_2)
        self.mode = QComboBox(self.centralwidget)
        self.mode.addItem("")
        self.mode.addItem("")
        self.mode.setObjectName(u"mode")
        self.modeRow.addWidget(self.mode)
        self.centralLayout.addLayout(self.modeRow)

        # "AI:" label + ai combo box, centered as a row. Hidden in PvP mode.
        self.label_3 = QLabel(self.centralwidget)
        self.label_3.setObjectName(u"label_3")
        self.aiRow = QHBoxLayout()
        self.aiRow.setObjectName(u"aiRow")
        self.aiRow.addWidget(self.label_3)
        self.ai = QComboBox(self.centralwidget)
        self.ai.addItem("")
        self.ai.addItem("")
        self.ai.setObjectName(u"ai")
        self.aiRow.addWidget(self.ai)
        self.centralLayout.addLayout(self.aiRow)

        # The board area takes all leftover space and keeps the board a
        # centered square inside it, however the window is sized.
        self.gridLayoutWidget = BoardArea(self.centralwidget)
        self.gridLayoutWidget.setObjectName(u"gridLayoutWidget")
        self.gridLayoutWidget.setSizePolicy(
            QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        self.centralLayout.addWidget(self.gridLayoutWidget, 1)
        self.boardWidget = QWidget(self.gridLayoutWidget)
        self.boardWidget.setObjectName(u"boardWidget")
        self.gridLayoutWidget.setBoard(self.boardWidget)
        self.board = QGridLayout(self.boardWidget)
        self.board.setSpacing(0)
        self.board.setObjectName(u"board")
        self.board.setContentsMargins(0, 0, 0, 0)
        for i in range(3):
            self.board.setRowStretch(i, 1)
            self.board.setColumnStretch(i, 1)
        self.cell_0_2 = QPushButton(self.boardWidget)
        self.cell_0_2.setObjectName(u"cell_0_2")
        font = QFont()
        font.setPointSize(32)
        self.cell_0_2.setFont(font)
        self.cell_0_2.setSizePolicy(
            QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Ignored)

        self.board.addWidget(self.cell_0_2, 0, 2, 1, 1)

        self.cell_1_2 = QPushButton(self.boardWidget)
        self.cell_1_2.setObjectName(u"cell_1_2")
        self.cell_1_2.setFont(font)
        self.cell_1_2.setSizePolicy(
            QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Ignored)

        self.board.addWidget(self.cell_1_2, 1, 2, 1, 1)

        self.cell_0_0 = QPushButton(self.boardWidget)
        self.cell_0_0.setObjectName(u"cell_0_0")
        self.cell_0_0.setFont(font)
        self.cell_0_0.setSizePolicy(
            QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Ignored)

        self.board.addWidget(self.cell_0_0, 0, 0, 1, 1)

        self.cell_1_1 = QPushButton(self.boardWidget)
        self.cell_1_1.setObjectName(u"cell_1_1")
        self.cell_1_1.setFont(font)
        self.cell_1_1.setSizePolicy(
            QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Ignored)

        self.board.addWidget(self.cell_1_1, 1, 1, 1, 1)

        self.cell_0_1 = QPushButton(self.boardWidget)
        self.cell_0_1.setObjectName(u"cell_0_1")
        self.cell_0_1.setFont(font)
        self.cell_0_1.setSizePolicy(
            QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Ignored)

        self.board.addWidget(self.cell_0_1, 0, 1, 1, 1)

        self.cell_2_0 = QPushButton(self.boardWidget)
        self.cell_2_0.setObjectName(u"cell_2_0")
        self.cell_2_0.setFont(font)
        self.cell_2_0.setSizePolicy(
            QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Ignored)

        self.board.addWidget(self.cell_2_0, 2, 0, 1, 1)

        self.cell_1_0 = QPushButton(self.boardWidget)
        self.cell_1_0.setObjectName(u"cell_1_0")
        self.cell_1_0.setFont(font)
        self.cell_1_0.setSizePolicy(
            QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Ignored)

        self.board.addWidget(self.cell_1_0, 1, 0, 1, 1)

        self.cell_2_1 = QPushButton(self.boardWidget)
        self.cell_2_1.setObjectName(u"cell_2_1")
        self.cell_2_1.setFont(font)
        self.cell_2_1.setSizePolicy(
            QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Ignored)

        self.board.addWidget(self.cell_2_1, 2, 1, 1, 1)

        self.cell_2_2 = QPushButton(self.boardWidget)
        self.cell_2_2.setObjectName(u"cell_2_2")
        self.cell_2_2.setFont(font)
        self.cell_2_2.setSizePolicy(
            QSizePolicy.Policy.Ignored, QSizePolicy.Policy.Ignored)

        self.board.addWidget(self.cell_2_2, 2, 2, 1, 1)

        # "Status:" label + status text, centered as a row.
        self.statusRow = QHBoxLayout()
        self.statusRow.setObjectName(u"statusRow")
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        self.statusRow.addWidget(self.label)
        self.status = QLabel(self.centralwidget)
        self.status.setObjectName(u"status")
        self.statusRow.addWidget(self.status)
        self.centralLayout.addLayout(self.statusRow)

        # Action buttons, centered and sized proportionally to the window.
        self.new_game = QPushButton(self.centralwidget)
        self.new_game.setObjectName(u"new_game")
        self.quit = QPushButton(self.centralwidget)
        self.quit.setObjectName(u"quit")
        self.buttonRow = QHBoxLayout()
        self.buttonRow.setObjectName(u"buttonRow")
        self.buttonRow.addWidget(self.new_game)
        self.buttonRow.addWidget(self.quit)
        self.centralLayout.addLayout(self.buttonRow)

        QTicTacToe.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(QTicTacToe)
        self.statusbar.setObjectName(u"statusbar")
        QTicTacToe.setStatusBar(self.statusbar)
        self.ai.hide()
        self.label_3.hide()

        self.retranslateUi(QTicTacToe)

        QMetaObject.connectSlotsByName(QTicTacToe)
    # setupUi

    def retranslateUi(self, QTicTacToe):
        QTicTacToe.setWindowTitle(
            QCoreApplication.translate(
                "QTicTacToe", u"Tic Tac Toe", None))
        self.label.setText(
            QCoreApplication.translate(
                "QTicTacToe", u"Status:", None))
        self.status.setText("")
        self.new_game.setText(
            QCoreApplication.translate(
                "QTicTacToe", u"New Game", None))
        self.quit.setText(
            QCoreApplication.translate(
                "QTicTacToe", u"quit", None))
        self.ai.setItemText(
            0, QCoreApplication.translate(
                "QTicTacToe", u"Random", None))
        self.ai.setItemText(
            1, QCoreApplication.translate(
                "QTicTacToe", u"Minimax", None))

        self.mode.setItemText(
            0, QCoreApplication.translate(
                "QTicTacToe", u"Player VS Player", None))
        self.mode.setItemText(
            1, QCoreApplication.translate(
                "QTicTacToe", u"Player VS AI", None))

        self.cell_0_2.setText("")
        self.cell_1_2.setText("")
        self.cell_0_0.setText("")
        self.cell_1_1.setText("")
        self.cell_0_1.setText("")
        self.cell_2_0.setText("")
        self.cell_1_0.setText("")
        self.cell_2_1.setText("")
        self.cell_2_2.setText("")
        self.label_2.setText(
            QCoreApplication.translate(
                "QTicTacToe", u"Game mode", None))
        self.label_3.setText(
            QCoreApplication.translate(
                "QTicTacToe", u"AI:", None))
    # retranslateUi
