# Define o formato das mensagens trocadas.

import json
import struct

MAX_MESSAGE_SIZE = 1024 * 1024

def encode_message(message: dict) -> bytes:
    """
    Converte um dicionário em bytes JSON.
    """

    json_text = json.dumps(message, ensure_ascii=False)
    return json_text.encode('utf-8')

def decode_message(message_bytes: bytes) -> dict:
    """
    Converte bytes JSON em um dicionário.
    """

    json_text = message_bytes.decode('utf-8')
    message = json.loads(json_text)

    if not isinstance(message, dict):
        raise ValueError("A mensagem deve ser um objeto JSON.")

    return message

def send_message(sock, message: dict):
    """
    Prepara o cabeçalho e envia a mensagem completa.
    """

    payload = encode_message(message)

    if len(payload) > MAX_MESSAGE_SIZE:
        raise ValueError(f"A mensagem excede o tamanho máximo de {MAX_MESSAGE_SIZE} bytes.")

    header = struct.pack("!I", len(payload))
    sock.sendall(header + payload)

def receive_exactly(sock, size: int) -> bytes:
    """
    Recebe exatamente 'size' bytes do socket.
    """

    data = bytearray()

    while len(data) < size:
        
        chunk = sock.recv(size - len(data))

        if not chunk:
            raise ConnectionError("Conexão fechada antes de receber todos os bytes.")
        data.extend(chunk)

    return bytes(data)

def recive_message(sock) -> dict:
    """
    Recebe a mensagem completa do socket.
    """

    header = receive_exactly(sock, 4)

    message_size = struct.unpack("!I", header)[0]

    if message_size == 0 or message_size > MAX_MESSAGE_SIZE:
        raise ValueError(f"Tamanho da mensagem inválido: {message_size} bytes.")

    payload = receive_exactly(sock, message_size)
    return decode_message(payload)