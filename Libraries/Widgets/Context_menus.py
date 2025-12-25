from PySide6.QtWidgets import *
from PySide6.QtGui import QAction
import os

class Stat_context(QMenu):
    def __init__(self,widget):
        super().__init__(widget)
        self.setStyleSheet("QMenu{border-radius 0px; background-color: black")
        self.roll_action = QAction("Roll stat",widget)
        self.addAction(self.roll_action)
        self.roll_action.triggered.connect(self.roll)
        self.addAction(QAction("More Info",widget))
    def roll(self):
        print("roll")

class Object_context(QMenu):
    def __init__(self,widget,actions):
        super().__init__(widget)
        for i in actions:
            self.roll_action = QAction(i,widget)
            self.addAction(self.roll_action)
            self.roll_action.triggered.connect(self.send)

    def send(self):
        print("roll")

class Map_context(QMenu):
    def __init__(self,widget):
        super().__init__(widget)
        self.add = QAction("Add character",widget)
        self.addAction(self.add)

class Dialog_add_character(QDialog):
    def __init__(self, game_name):
        super().__init__()
        self.lay = QVBoxLayout()
        self.setLayout(self.lay)
        self.ac = False

        self.lab = QLabel("Add Character: ")
        self.lay.addWidget(self.lab)

        self.comb = QComboBox()
        self.lay.addWidget(self.comb)
        self.comb.addItems(os.listdir(f"games/{game_name}/characters"))

        self.butt = QDialogButtonBox(QDialogButtonBox.StandardButton.Cancel | QDialogButtonBox.StandardButton.Ok)
        
        self.lay.addWidget(self.butt)
    
        self.butt.accepted.connect(self.acc)
        self.butt.rejected.connect(self.close)

    def acc(self):
        self.ac = True
        self.close()

    def exec(self):
        super().exec()
        return self.comb.itemText(self.comb.currentIndex()).split(".")[0], self.ac