# Testes para o protocolo de comunicação

from shared.protocol import encode_message, decode_message

original={
    "type": 'identification',
    "agent-id": '12345',
    "version": '1.0'
}

encoded = encode_message(original)
print("Mensagem codificada: ", encoded)

decoded = decode_message(encoded)
print("\nMensagem decodificada: ", decoded)

print("\nMensagens iguais? ", original == decoded)