# Testes para o protocolo de comunicação
import socket
import struct

from shared.protocol import recive_message, encode_message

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

sock_a.close()
sock_b.close()