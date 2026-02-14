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
from PySide6.QtWidgets import (QApplication, QComboBox, QGridLayout, QLabel,
                               QLayout, QMainWindow, QPushButton, QSizePolicy,
                               QStatusBar, QWidget)


class Ui_QTicTacToe(object):
    def setupUi(self, QTicTacToe):
        if not QTicTacToe.objectName():
            QTicTacToe.setObjectName(u"QTicTacToe")
        QTicTacToe.resize(352, 487)
        self.centralwidget = QWidget(QTicTacToe)
        self.centralwidget.setObjectName(u"centralwidget")
        self.label = QLabel(self.centralwidget)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(130, 320, 49, 19))
        self.status = QLabel(self.centralwidget)
        self.status.setObjectName(u"status")
        self.status.setGeometry(QRect(180, 320, 81, 22))
        self.new_game = QPushButton(self.centralwidget)
        self.new_game.setObjectName(u"new_game")
        self.new_game.setGeometry(QRect(110, 370, 131, 27))
        self.quit = QPushButton(self.centralwidget)
        self.quit.setObjectName(u"quit")
        self.quit.setGeometry(QRect(110, 400, 131, 27))
        self.ai = QComboBox(self.centralwidget)
        self.ai.addItem("")
        self.ai.addItem("")
        self.ai.setObjectName(u"ai")
        self.ai.setGeometry(QRect(100, 60, 151, 27))
        self.mode = QComboBox(self.centralwidget)
        self.mode.addItem("")
        self.mode.addItem("")
        self.mode.setObjectName(u"mode")
        self.mode.setGeometry(QRect(100, 30, 151, 27))
        self.gridLayoutWidget = QWidget(self.centralwidget)
        self.gridLayoutWidget.setObjectName(u"gridLayoutWidget")
        self.gridLayoutWidget.setGeometry(QRect(90, 120, 181, 181))
        self.board = QGridLayout(self.gridLayoutWidget)
        self.board.setSpacing(0)
        self.board.setObjectName(u"board")
        self.board.setSizeConstraint(
            QLayout.SizeConstraint.SetDefaultConstraint)
        self.board.setContentsMargins(0, 0, 0, 0)
        self.cell_0_2 = QPushButton(self.gridLayoutWidget)
        self.cell_0_2.setObjectName(u"cell_0_2")
        font = QFont()
        font.setPointSize(32)
        self.cell_0_2.setFont(font)

        self.board.addWidget(self.cell_0_2, 0, 2, 1, 1)

        self.cell_1_2 = QPushButton(self.gridLayoutWidget)
        self.cell_1_2.setObjectName(u"cell_1_2")
        self.cell_1_2.setFont(font)

        self.board.addWidget(self.cell_1_2, 1, 2, 1, 1)

        self.cell_0_0 = QPushButton(self.gridLayoutWidget)
        self.cell_0_0.setObjectName(u"cell_0_0")
        self.cell_0_0.setFont(font)

        self.board.addWidget(self.cell_0_0, 0, 0, 1, 1)

        self.cell_1_1 = QPushButton(self.gridLayoutWidget)
        self.cell_1_1.setObjectName(u"cell_1_1")
        self.cell_1_1.setFont(font)

        self.board.addWidget(self.cell_1_1, 1, 1, 1, 1)

        self.cell_0_1 = QPushButton(self.gridLayoutWidget)
        self.cell_0_1.setObjectName(u"cell_0_1")
        self.cell_0_1.setFont(font)

        self.board.addWidget(self.cell_0_1, 0, 1, 1, 1)

        self.cell_2_0 = QPushButton(self.gridLayoutWidget)
        self.cell_2_0.setObjectName(u"cell_2_0")
        self.cell_2_0.setFont(font)

        self.board.addWidget(self.cell_2_0, 2, 0, 1, 1)

        self.cell_1_0 = QPushButton(self.gridLayoutWidget)
        self.cell_1_0.setObjectName(u"cell_1_0")
        self.cell_1_0.setFont(font)

        self.board.addWidget(self.cell_1_0, 1, 0, 1, 1)

        self.cell_2_1 = QPushButton(self.gridLayoutWidget)
        self.cell_2_1.setObjectName(u"cell_2_1")
        self.cell_2_1.setFont(font)

        self.board.addWidget(self.cell_2_1, 2, 1, 1, 1)

        self.cell_2_2 = QPushButton(self.gridLayoutWidget)
        self.cell_2_2.setObjectName(u"cell_2_2")
        self.cell_2_2.setFont(font)

        self.board.addWidget(self.cell_2_2, 2, 2, 1, 1)

        self.label_2 = QLabel(self.centralwidget)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setGeometry(QRect(120, 10, 91, 20))
        self.label_3 = QLabel(self.centralwidget)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setGeometry(QRect(70, 60, 31, 20))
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
