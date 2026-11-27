# Inicia o agente na VM e estabelece comunicação.

import socket

HOST = "127.0.0.1"
PORT = 5000

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))

print(f"Conectado ao servidor em {HOST}:{PORT}")

client_socket.close()