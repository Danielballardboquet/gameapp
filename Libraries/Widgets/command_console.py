from PySide6.QtWidgets import *
from PySide6.QtCore import Qt
from PySide6.QtGui import QKeyEvent
import Libraries.Widgets.Context_menus as cm
from Settings.Settings import global_client_socket_handler,global_server_socket_handler, characters, game_name
import json
import os

help = """-New: create a new entity
            -Character"""

class command_console(QScrollArea):
    def __init__(self,game_name):
        super().__init__()
        self.setStyleSheet("background-color: black; color: white")
        self.label = QLabel(">")
        self.setWidget(self.label)
        self.setWidgetResizable(True)
        self.label.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.game_name = game_name
        self.Ma = False

    def keyPressEvent(self, event : QKeyEvent):
        if event.key() == 16777248:
            self.Ma = True
        elif event.key() == 16777220:
            self.process_command(self.label.text().split("\n")[-1][1:])
            self.label.setText(self.label.text() + "\n>")
        elif event.key() == 16777219:
            if self.label.text()[-1] != ">":
              self.label.setText(self.label.text()[:-1])  
        else:
            if self.Ma:
                self.label.setText(self.label.text() + chr(event.key()))
                self.Ma = False
            else:
                self.label.setText(self.label.text() + chr(event.key()).lower())

        return super().keyPressEvent(event)

    def print_console(self,message):
        self.label.setText(self.label.text() + "\n" +message)

    def process_command(self,command):

        if command == "help":
            self.print_console(help)


        elif command.split(" ")[0] == "new":
            if command.split(" ")[1] == "character":
                self.add_character(command.split(" ")[2])


        elif command.split(" ")[0] == "template":
            if command.split(" ")[1] == "add":
                if command.split(" ")[2] == "object":
                    self.add_object(command.split(" ")[3],command.split("'")[1],command.split("'")[2].split(" ")[1:])
                if command.split(" ")[1] == "Skills":
                    None

            if command.split(" ")[1] == "list":
                if command.split(" ")[2] == "stats":
                    self.list_stats()
        

        elif command.split(" ")[0] == "list":
            try:
                for i in os.listdir(f"games/{self.game_name}/{command.split(" ")[1]}"):
                    self.print_console(i + "\n")
            except:
                self.print_console("Error: " + f"games/{self.game_name}/{command.split(" ")[1]} " + "do not exist"+ "\n")
        

        elif command.split(" ")[0] == "change":
            if command.split(" ")[1] == "stats":
                self.change_stats(command.split(" ")[2],command.split(" ")[3],command.split(" ")[4],command.split(" ")[5])

            elif command.split(" ")[1] == "add":
                if command.split(" ")[2] == "object":
                    self.change_add_object(command.split(" ")[3],command.split(" ")[4])
                elif command.split(" ")[2] == "Weapon":
                    None

    def change_add_object(self, name, object):

        global_server_socket_handler.syn(f"change add object {name} {object}")
        with open(f"games/{self.game_name}/characters/{name}.json","r") as file:
           template = json.loads(file.read())

        with open(f"games/{self.game_name}/objects/objects.json","r") as file:
           objects = json.loads(file.read())

        for i in objects:
            if i["name"] == object:
                template["objects"].append(i)
        
        with open(f"games/{self.game_name}/characters/{name}.json","w") as file:
           file.write(json.dumps(template))

    def add_object(self,name, description, actions):
        e = os.path.exists(f"games/{self.game_name}/objects/objects.json")
        if e:
            with open(f"games/{self.game_name}/objects/objects.json","r") as file:
                template = json.loads(file.read())
        else:
            template = []
        d = {}
        d["name"] = name
        d["Description"] = description
        d["actions"] = actions

        template.append(d)

        with open(f"games/{self.game_name}/objects/objects.json","w") as file:
                file.write(json.dumps(template))

    def change_stats(self, character_name, stat_class, Stat_name, Level):
        global_server_socket_handler.syn(f"change stats {character_name} {stat_class} {Stat_name} {Level}")

        with open(f"games/{self.game_name}/characters/{character_name}.json","r") as file:
           template = json.loads(file.read())

        for i in template["stats"]:
            if i["name"] == stat_class:
                for j in i[stat_class]:
                    if j["name"] == Stat_name:
                        j["Level"] = int(Level)
                        self.print_console("Success: Atribute changed")
        
        with open(f"games/{self.game_name}/characters/{character_name}.json","w") as file:
           file.write(json.dumps(template))
    
    def list_stats(self):
        with open(f"games/{self.game_name}/templates/character.json","r") as file:
           template = json.loads(file.read())

        for i in template["stats"]:
            name = i["name"]
            self.print_console("Name: "+ name +"     Shape: "+i["shape"])
            for j in i[name]:
                self.print_console("    Name: "+j["name"] +"     Description: "+j["Description"])
        

    def add_character(self,name):
       with open(f"games/{self.game_name}/templates/character.json","r") as file:
           template = json.loads(file.read())
       template["Name"] = name

       with open(f"games/{self.game_name}/characters/{template["Name"]}.json","w") as file:
           file.write(json.dumps(template))
    