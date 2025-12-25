class handler():
    activated = False
    def __init__(self):
        None

    def bind(self,ip):
        self.activated = True
        self.ip, self.host = self.decode(ip)

    def sent(self, command):
        cmd = command.split()

        first_command = cmd[0]

        if first_command == "request":
            self.take_info(cmd[1:])

        elif first_command == "dices":
            self.launch_dices(cmd[1:])

        elif first_command == "map":
            self.map(cmd[1:])
    


        