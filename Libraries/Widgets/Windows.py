from PySide6.QtWidgets import *
from PySide6.QtCore import Qt
from PySide6.QtGui import QKeyEvent
import Libraries.Widgets.Context_menus as cm
from Libraries.Widgets.command_console import command_console
from Libraries.Widgets.Map import Map
from Settings.Settings import global_client_socket_handler,global_server_socket_handler, characters
from PySide6.QtGui import QPixmap,QTextFormat
import json

class Main_dialog(QDialog):
    def __init__(self,games, client):
        super().__init__()

        self.setWindowTitle("Game Settings")

        self.lay = QVBoxLayout()
        self.setLayout(self.lay)

        self.Line = QLineEdit()
        self.Line.setPlaceholderText("IP:Host")
        self.lay.addWidget(self.Line)
        games.append("New")

        self.com= QComboBox()
        self.com.currentTextChanged.connect(self.combo)
        self.com.addItems(games)
        self.lay.addWidget(self.com)

        
        self.nLine = QLineEdit()
        self.nLine.setPlaceholderText("Game name")
        if len(games) == 1:
            self.lay.addWidget(self.Line)


    def combo(self,text):
        if text == "New":
            self.lay.addWidget(self.nLine)

    def exec(self):
        super().exec()
        try:
            ip = self.Line.text().split(":")[0]
            host = self.Line.text().split(":")[1]
        except:
            None
        if len(self.nLine.text()) != 0:
            game_name = self.nLine.text()
        else:
            game_name = self.com.currentText()

        return ip,host, game_name

        
class Label(QWidget):
    def __init__(self, j):
        super().__init__()

        self.setStyleSheet("""QWidget{background-color : Gainsboro; border-radius: 10px; border-style: solid; border-width: 1px; border-color: grey}
                           QWidget:hover{background-color : Grey; border-radius: 10px; border-style: solid; border-width: 1px; border-color: grey} 
                           QLabel:hover{border-width: 0px; background-color: transparent}""")

        self.lay = QGridLayout()
        self.setLayout(self.lay)
        self.lay.addWidget(QLabel("Name: {}".format(j["name"])),0,0,1,1)
        self.lay.addWidget(QLabel("Class: {}".format(j["class"])),0,1,1,1)
        self.lay.addWidget(QLabel("Description: {}".format(j["Description"])),1,0,1,2)

        self.actions = j["actions"]

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.RightButton:
            Sc = cm.Object_context(self,self.actions)
            Sc.exec(self.mapToGlobal(event.pos()))

class objects(QWidget):
    def __init__(self,p):
        super().__init__()
        self.grid = QVBoxLayout()
        self.setLayout(self.grid)

        self.scr = QScrollArea()

        self.grid.addWidget(self.scr)

        self.objects = QWidget()
        self.scr.setWidget(self.objects)
        self.scr.setWidgetResizable(True)
        self.object_layout = QVBoxLayout()
        self.objects.setLayout(self.object_layout)

        self.object_layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        for i in p:
            self.object_layout.addWidget(Label(i))

class stat(QWidget):
    def __init__(self,j):
        super().__init__()
        self.la = QHBoxLayout()
        self.setStyleSheet("""QWidget{background-color : Gainsboro; border-radius: 10px; border-style: solid; border-width: 1px; border-color: grey}
                           QWidget:hover{background-color : Grey; border-radius: 10px; border-style: solid; border-width: 1px; border-color: grey} 
                           QLabel{border-width: 0px; background-color: transparent}""")
        self.setLayout(self.la)
        print(j)

        try:
            self.image = QLabel("Placeholder")
        except:
            None

        self.info = QWidget()
        self.la.addWidget(self.info)

        self.linfo = QGridLayout()
        self.info.setLayout(self.linfo)

        self.linfo.addWidget(QLabel(f"Name: {j["name"]}"),0,0)
        self.linfo.addWidget(QLabel(f"Description: {j["Description"]}"),1,0,1,2)
        self.linfo.addWidget(QLabel(f"Level: {j["Level"]}"),0,1)
        
    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.RightButton:
            Sc = cm.Stat_context(self)
            Sc.exec(self.mapToGlobal(event.pos()))   
            
class Stats(QScrollArea):
    def __init__(self,j, game_name):
        super().__init__()
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.setStyleSheet("background-color: white")

        self.main_widget = QWidget()

        self.setWidget(self.main_widget)
        self.setWidgetResizable(True)

        self.main_layout = QVBoxLayout()
        self.main_widget.setLayout(self.main_layout)

        self.main_layout.setAlignment(Qt.AlignmentFlag.AlignTop )

        #################################

        self.first_layout = QGridLayout()
        self.first_widget = QWidget()

        self.first_widget.setLayout(self.first_layout)

        self.name = QLabel("Name: {}".format(j["Name"]))
        self.player = QLabel("Player: {}".format(j["Player"]))

        self.image = QLabel()

        pixmap = QPixmap(f"games/{game_name}/images/character.jpg")
        pixmap = pixmap.scaled(100,100)
        self.image.setFixedSize(100,100)

        self.image.setPixmap(pixmap)
        self.image.setScaledContents(True)

        self.first_layout.addWidget(self.name,0,0)
        self.first_layout.addWidget(self.player,0,1)

        self.life_label = QLabel("Health:")
        self.life_bar = QProgressBar(value=100)
        self.life_bar.setTextVisible(False)
        self.life_bar.setFixedSize(100,10)

        self.mana_label = QLabel("Mana:")
        self.mana_bar = QProgressBar(value=100)
        self.mana_bar.setTextVisible(False)
        self.mana_bar.setFixedSize(100,10)

        self.life_bar.setWindowIconText("Health")
        self.life_bar.setStyleSheet("background-color: red")

        self.first_layout.addWidget(self.life_label,1,0,1,1)
        self.first_layout.addWidget(self.mana_label,2,0,1,1)

        self.first_layout.addWidget(self.life_bar,1,1,1,1)
        self.first_layout.addWidget(self.mana_bar,2,1,1,1)

        self.first_layout.addWidget(self.image,0,2,3,1)

        self.main_layout.addWidget(self.first_widget)

        ######################################
        
        self.Character_Sheet = []
        self.grids = []


        for i in j["stats"]:

            self.Character_Sheet.append(QGroupBox("{}".format(i["name"])))

            self.Character_Sheet[-1]
            

            self.grids.append(QGridLayout())

            self.Character_Sheet[-1].setLayout(self.grids[-1])

            shape = i["shape"].split("x")

            for k in range(int(shape[0])):
                for l in range(int(shape[1])):
                    self.grids[-1].addWidget(stat(i["Atributes"][k*int(shape[1])+l]),k,l)
        
            self.main_layout.addWidget(self.Character_Sheet[-1])

        

class Charcter(QTabWidget):
    def __init__(self, j, game_name):
        super().__init__()

        self.setTabPosition(QTabWidget.TabPosition.West)

        self.addTab(Stats(j,game_name=game_name),"Stats")
        self.addTab(objects(j["objects"]),"Objects")
        self.addTab(objects(j["weapons"]),"Weapons")
        self.addTab(QWidget(),"Hability")


class Main_Window(QMainWindow):
    def __init__(self,j,game_name, sock):
        super().__init__()
        admin = True
        self.sock = sock

        self.main_table = QTabWidget()

        self.setCentralWidget(self.main_table)
        self.main_table.addTab(Charcter(j,game_name),"Character")
        #self.main_table.addTab(QWidget(),"Shop")
        self.main_table.addTab(Map(game_name,True), "Map")
        if admin:
            self.main_table.addTab(command_console(game_name), "Command Console")

    def mouseDoubleClickEvent(self, event):
        if event.button() == Qt.MouseButton.RightButton:
            index = self.main_table.currentIndex()

            widget = self.main_table.widget(index)
            widget.setParent(None)

            try:
                self.New_windows.append(widget)
            except:
                self.New_windows = [widget]

            self.New_windows[-1].show()
            
        
