import Libraries.NetHadler.client as cl
import Libraries.NetHadler.server as sr

global_client_socket_handler = cl.Client()
global_server_socket_handler = sr.Server()
characters = []
game_name = None