# Inicia o servidor e aguarda conexões.

import socket, base64, hmac

from shared.protocol import recive_message, send_message
from shared.auth import generate_nonce, encode_nonce, generate_hmac
from shared.cmd import cmd

SHARED_SECRET = b"lab_secret_123456789"
HOST = "0.0.0.0"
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
            # Após a autenticação bem-sucedida, o servidor aguarda comandos do usuário para enviar ao agente. Quando um comando é recebido, ele é enviado ao agente para execução e a saída do comando é recebida de volta.
        while True:
            command = input("Digite o comando a ser enviado ao agente: ")
            command_message = {
                "type": "cmd",
                "command": command
            }
            send_message(client_socket, command_message)
            print(f"Comando enviado: {command}")

            # Recebe a resposta do agente após a execução do comando.
            response_message = recive_message(client_socket)
            if response_message.get("type") == "cmd_response":
                print(f"Saída do comando:\n{response_message['output']}")
                if response_message['error']:
                    print(f"Erros do comando:\n{response_message['error']}")
            else:
                print("Resposta inesperada recebida do agente.")
    else:
        print("Falha na autenticação: assinatura inválida.")
else:
    print("Resposta inesperada do agente.")

client_socket.close()
server_socket.close()