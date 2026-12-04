# Inicia o servidor e aguarda conexões.

import socket, base64, hmac

from shared.protocol import recive_message, send_message
from shared.auth import generate_nonce, encode_nonce, generate_hmac

SHARED_SECRET = b"lab_secret_123456789"
HOST = "127.0.0.1"
PORT = 5000

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_socket.bind((HOST, PORT))

server_socket.listen()

print(f"Servidor escutando em {HOST}:{PORT}")

client_socket, client_address = server_socket.accept()

print(f"Conexão estabelecida com {client_address}")

response = recive_message(client_socket)

nonce = generate_nonce()  # Gera um nonce aleatório para autenticação segura
encoded_nonce = encode_nonce(nonce)  # Codifica o nonce em base64 para transmissão segura

challange = {
    "type": "challenge",
    "nonce": encoded_nonce
}

send_message(client_socket, challange)
print(f"Desafio enviado: {challange}")

message = recive_message(client_socket)

# Verifica se a resposta recebida é do tipo "authentication_response" e se a assinatura recebida corresponde à assinatura esperada gerada com o nonce e a chave secreta compartilhada.
if message.get("type") == "authentication_response":
    # Decodifica a assinatura recebida do cliente de base64 para bytes.
    received_signature = base64.b64decode(
        message["signature"],
        validate=True
    )

    # Gera a assinatura esperada usando o nonce e a chave secreta compartilhada.
    expected_signature = generate_hmac(
        SHARED_SECRET, 
        nonce
    )

    # Compara a assinatura recebida com a assinatura esperada usando hmac.compare_digest para evitar ataques de timing.
    if hmac.compare_digest(received_signature, expected_signature):
        print("Autenticação bem-sucedida!")
    else:
        print("Falha na autenticação: assinatura inválida.")
else:
    print("Resposta inesperada do agente.")


client_socket.close()
server_socket.close()