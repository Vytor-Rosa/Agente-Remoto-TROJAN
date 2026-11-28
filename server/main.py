# Inicia o servidor e aguarda conexões.

import socket

from shared.protocol import recive_message, send_message

HOST = "127.0.0.1"
PORT = 5000

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_socket.bind((HOST, PORT))

server_socket.listen()

print(f"Servidor escutando em {HOST}:{PORT}")

client_socket, client_address = server_socket.accept()

print(f"Conexão estabelecida com {client_address}")

message = recive_message(client_socket)
print(f"Mensagem recebida: {message}")

send_message(client_socket, {"type": "acknowledgment", "status": "accepted", "agent-id": message.get("agent-id")})
print(f"Mensagem enviada")

client_socket.close()
server_socket.close()