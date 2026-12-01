# Testes para o protocolo de comunicação
import socket
import struct

from shared.protocol import recive_message, encode_message
from shared.auth import generate_nonce, encode_nonce, decode_nonce

sock_a, sock_b = socket.socketpair()

original={
    "type": 'identification',
    "agent-id": '12345',
    "version": '1.0'
}

payload = encode_message(original)
header = struct.pack("!I", len(payload))

# Envia o cabeçalho em partes

sock_a.sendall(header[:2])  # Envia os primeiros 2 bytes do cabeçalho
sock_a.sendall(header[2:])  # Envia os últimos 2 bytes do cabeçalho

# Envia o payload em pequenos pedaços

for i in range(0, len(payload), 5):
    sock_a.sendall(payload[i:i+5])  # Envia 5 bytes de cada vez

receive_message = recive_message(sock_b)

print("Mensagem original:", original)
print("\nMensagem recebida:", receive_message)
print("\nResultado do teste:", original == receive_message)

nonce_a = generate_nonce()  # Gera um nonce aleatório para autenticação segura
nonce_b = generate_nonce()  # Gera outro nonce aleatório para autenticação segura

nonce_a_encoded = encode_nonce(nonce_a)  # Codifica o nonce em base64 para transmissão segura
noce_a_decoded = decode_nonce(nonce_a_encoded)  # Decodifica o nonce de volta para bytes

print("\nNonce A encode test:", nonce_a == noce_a_decoded)  # Verifica se o nonce original e o decodificado são iguais

sock_a.close()
sock_b.close()