from PySide6.QtGui import *
from PySide6.QtWidgets import *
from PySide6.QtCore import Qt,QPointF
import os
from Libraries.Widgets.Context_menus import Map_context, Dialog_add_character
from PySide6.QtGui import QBrush, QPen

class Map(QGraphicsView):
    characters = []
    def __init__(self,game_name, server):
        super().__init__()
        self.move = False
        self.game_name = game_name
        
        pixmap = QPixmap(f"games/{game_name}/images/map.jpg")
        self.sce = QGraphicsScene(0,0,pixmap.size().width(),pixmap.size().height())
        self.map = self.sce.addPixmap(pixmap)

        self.map.setPos(0,0)
        self.setScene(self.sce)

        self.selected = None

        self.setTransformationAnchor(self.ViewportAnchor.AnchorUnderMouse)     
    
    def mousePressEvent(self, event : QMouseEvent):
        if event.button() == Qt.MouseButton.LeftButton:
            y = self.verticalScrollBar().sliderPosition()
            x = self.horizontalScrollBar().sliderPosition()
            self.p = event.localPos() + QPointF(x,y)
            for i in self.characters:
                if i.pos.x() < self.p.x() and self.p.x() < i.pos.x() + i.size.x() and i.pos.y() < self.p.y() and self.p.y() < i.pos.y() + i.size.y(): 
                    self.selected = i

        if event.button() == Qt.MouseButton.RightButton:
            ctx = Map_context(self)
            y = self.verticalScrollBar().sliderPosition()
            x = self.horizontalScrollBar().sliderPosition()
            self.p = event.localPos() + QPointF(x,y)

            ctx.add.triggered.connect(self.addCharacter)
            
            ctx.exec(event.globalPos())

    def mouseMoveEvent(self, event):
        if self.selected != None:
            y = self.verticalScrollBar().sliderPosition()
            x = self.horizontalScrollBar().sliderPosition()
            self.selected.pixmap.setPos(event.localPos() + QPointF(x,y))
    
    def mouseReleaseEvent(self, event : QMouseEvent):
            if event.button() == Qt.MouseButton.LeftButton and self.selected != None:
                y = self.verticalScrollBar().sliderPosition()
                x = self.horizontalScrollBar().sliderPosition()
                self.selected.pixmap.setPos(event.localPos() + QPointF(x,y))
                self.selected.pos = event.localPos() + QPointF(x,y)
                self.selected = None

    def push_map(self,map_name):
        pixmap = QPixmap(f"games/{self.game_name}/images/{map_name}.jpg")
        self.map.setPixmap(pixmap)

    def addCharacter(self):
        Dial = Dialog_add_character(self.game_name)

        name, push = Dial.exec()   
        if push:
            pixmap = QPixmap(f"games/{self.game_name}/images/{name}_token.jpg")
            pixmap = pixmap.scaled(100,100)
            self.characters.append(character(self.sce.addPixmap(pixmap),name,self.p,QPointF(100,100)))
            self.characters[-1].pixmap.setPos(self.p)

class character():
    def __init__(self,object, name, pos, size):
        self.pixmap = object
        self.pos = pos
        self.name = name
        self.size = size