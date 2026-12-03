# Inicia o agente na VM e estabelece comunicação.

import socket

from shared.protocol import send_message, recive_message
from shared.auth import generate_nonce, decode_nonce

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

if received_message.get("type") == "challenge":
    received_message_decoded = decode_nonce(received_message["nonce"])
    print(f"Nonce recebido e decodificado: {received_message_decoded}")
else:
    print("Mensagem inesperada recebida do servidor.")


client_socket.close()