# Define o formato das mensagens trocadas.

import json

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

