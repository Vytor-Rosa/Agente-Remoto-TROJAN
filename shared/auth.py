# Gera desafios aleatórios para autenticação de usuários.

import hmac, base64, secrets, hashlib

def generate_nonce() -> bytes:
    return secrets.token_bytes(32)  # Gera um nonce de 32 bytes (256 bits) para autenticação segura.

def encode_nonce(nonce: bytes) -> str:
    return base64.b64encode(nonce).decode("ascii")  # Codifica o nonce em base64 para transmissão segura.

def decode_nonce(encoded_nonce: str) -> bytes:
    return base64.b64decode(encoded_nonce)

def generate_hmac(key: bytes, message: bytes) -> bytes:
    return hmac.new(key, message, hashlib.sha256).digest()  # Gera um HMAC usando SHA-256 para autenticação de mensagens.