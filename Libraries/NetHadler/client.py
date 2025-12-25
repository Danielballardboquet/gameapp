import socket
import threading
import os
from PySide6.QtGui import QPixmap
import time

class Client():
    Slot = {}
    def __init__(self):
        super().__init__()
    
    def bind(self,ip, host):
        self.sq = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sq.connect((ip,host))
        self.recv_main_thread = threading.Thread(target=self.recive, args=())
        self.recv_main_thread.start()
    
    def load_pixmap(self,name):
        if os.path.exists(name) == False:
            file_name = name.split("/")[-1]
            self.send("request images {file_name}")
            time.sleep(0.1)
        
        return QPixmap(name)
            
    def send(self, message):
        self.sq.send(message.encode("utf-8"))
        
    def connect(self,function,name):
        self.Slot[name] = function

    def recive(self):
        while True:
            message = self.sq.recv(1024).decode()
            cmd = message.split(" ")
            print(message)

            if cmd[0] == "execute":
                try:
                    self.Slot[cmd[1]](message)
                except:
                    None

def printm(message):
    print(message)
        

        



        