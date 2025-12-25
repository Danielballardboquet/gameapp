import socket
import threading
import os
from PySide6.QtGui import QPixmap

class Server():
    sockets = {}
    Slot = {}
    game = "None"

    users = []
    rev = []

    def __init__(self):
        super().__init__()

    def bind(self,port):
        self.recv_thread = threading.Thread(target=self.bind_thread, args=(port,))
        self.recv_thread.start()

    def bind_thread(self, port):
        print(port)
        while True:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sq:
                sq.bind(("",port))
                sq.listen(5)

                conn, addr = sq.accept()
                print(addr)
                data = conn.recv(1024).decode()
                self.sockets[data] = [conn,addr]
                print(data)
                self.users.append(data)
                self.rev.append(threading.Thread(target=self.recive,args=(data,)))
                self.rev[-1].start()

    def syn(self,command):
        for i in self.users:
            self.send(i,command)

    def send(self,name,message):
        self.sockets[name][1].sendall(message)

    def recive(self,name):
        while True:
            message = self.sockets[name][1].recv(1024).decode()
            cmd = message.split(" ")

            if cmd[0] == "execute":
                try:
                    self.Slot[cmd[1]](message)
                except:
                    None

            if cmd[0] == "request":
                self.request(name,cmd[1],cmd[2])

            if cmd[0] == "push":
                self.push(cmd[1], cmd[2], message[len(cmd[0]) + len(cmd[1])+len(cmd[2])+3:])

    def load_pixmap(self,name):  
        return QPixmap(name)
    
    def push(self,dir,file, data):
        with open(f"games/{self.game}/{dir}/{file}", "r") as file:
            file.write(data)

    def request(self,name,dir,file):
        with open(f"games/{self.game}/{dir}/{file}", "r") as file:
            self.send(name,f"push {dir} {file} " + file.read())
    