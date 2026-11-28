# Inicia o agente na VM e estabelece comunicação.

import socket

from shared.protocol import send_message, recive_message

HOST = "127.0.0.1"
PORT = 5000

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))

print(f"Conectado ao servidor em {HOST}:{PORT}")

message = {
    "type": 'identification',
    "agent-id": '12345',
    "version": '1.0'
}

send_message(client_socket, message)

print(f"Mensagem enviada")

received_message = recive_message(client_socket)
print(f"Mensagem recebida: {received_message}")

client_socket.close()