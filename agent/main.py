# Inicia o agente na VM e estabelece comunicação.

import socket
import base64

from shared.auth import decode_nonce, generate_hmac
from shared.protocol import send_message, recive_message
from shared.cmd import cmd

SHARED_SECRET = b"lab_secret_123456789"
HOST = "191.253.121.147"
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

    signature = generate_hmac(SHARED_SECRET, received_message_decoded)

    encoded_signature = base64.b64encode(signature).decode("ascii")

    response = {
        "type": "authentication_response",
        "signature": encoded_signature
    }

    send_message(client_socket, response)

    print("Resposta de autenticação enviada!")

    # Aguarda comandos do servidor e executa-os usando a função cmd. A saída do comando é enviada de volta ao servidor.
    while True:
        command = recive_message(client_socket)
        if command.get("type") == "cmd":
            cmd(client_socket, command["command"])
        else:
            print("Mensagem inesperada recebida do servidor.")

else:
    print("Mensagem inesperada recebida do servidor.")


client_socket.close()