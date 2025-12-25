from PySide6.QtWidgets import QApplication
from PySide6.QtWidgets import QDialog
import Libraries.Widgets.Windows as Window
from Libraries.NetHadler.client import Client
from Libraries.NetHadler.server import Server
import json
import os
import argparse
from Settings.Settings import global_client_socket_handler,global_server_socket_handler,game_name

game_name = "test"
cli = False
dirname = os.path.dirname(os.path.abspath(__file__))

app = QApplication()

js = os.path.exists(os.path.join(dirname,f"games"))
if js == False:
    os.mkdir(os.path.join(dirname,f"games"))

game_list = os.listdir(os.path.join(dirname,f"games"))

dial = Window.Main_dialog(game_list,cli)

try:
    ip, host, game_name = dial.exec()
except:
    exit()

if cli:
    global_client_socket_handler.bind(ip,host)
    sock = global_client_socket_handler

else:
    global_server_socket_handler.bind(host)
    sock = global_server_socket_handler

js = os.path.exists(os.path.join(dirname,f"games/{game_name}"))

if js == False:
    os.mkdir(os.path.join(dirname,f"games/{game_name}"))
    os.mkdir(os.path.join(dirname,f"games/{game_name}/images"))
    os.mkdir(os.path.join(dirname,f"games/{game_name}/objects"))
    os.mkdir(os.path.join(dirname,f"games/{game_name}/skills"))
    os.mkdir(os.path.join(dirname,f"games/{game_name}/characters"))
    os.mkdir(os.path.join(dirname,f"games/{game_name}/templates"))

if js == False and cli:
    sock.sent("request character -s {name} ")

js = os.path.exists(os.path.join(dirname,f"{game_name}/character.json"))

if js and cli:
    with open(os.path.join(dirname,f"{game_name}/characters/character.json"), "r") as file:
        j = json.loads(file.read())

else:
    j = {"Name" : "Default","Player": "Default",
    "stats": [{"name": "Atributes", "shape": "1x2","Atributes" : [{"name" : "Strenght", "Level" : 1, "Description" : "Strenght"},{"name" : "charisma", "Level" : 1, "Description" : "charisma"}]}],
    "objects" : [],
    "weapons" : []
    }
   
main = Window.Main_Window(j,game_name, sock)
main.show()

app.exec()