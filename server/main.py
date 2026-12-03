# Inicia o servidor e aguarda conexões.

import socket

from shared.protocol import recive_message, send_message
from shared.auth import generate_nonce, encode_nonce

HOST = "127.0.0.1"
PORT = 5000

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_socket.bind((HOST, PORT))

server_socket.listen()

print(f"Servidor escutando em {HOST}:{PORT}")

client_socket, client_address = server_socket.accept()

print(f"Conexão estabelecida com {client_address}")

nonce = generate_nonce()  # Gera um nonce aleatório para autenticação segura
encoded_nonce = encode_nonce(nonce)  # Codifica o nonce em base64 para transmissão segura

challange = {
    "type": "challenge",
    "nonce": encoded_nonce
}

send_message(client_socket, challange)
print(f"Desafio enviado: {challange}")

client_socket.close()
server_socket.close()