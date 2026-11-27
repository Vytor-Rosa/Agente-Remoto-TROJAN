# Inicia o servidor e aguarda conexões.

import socket

HOST = "127.0.0.1"
PORT = 5000

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_socket.bind((HOST, PORT))

server_socket.listen()

print(f"Servidor escutando em {HOST}:{PORT}")

client_socket, client_address = server_socket.accept()

print(f"Conexão estabelecida com {client_address}")

client_socket.close()
server_socket.close()