# Gera desafios aleatórios para autenticação de usuários.

import secrets
import base64

def generate_nonce() -> bytes:
    return secrets.token_bytes(32)  # Gera um nonce de 32 bytes (256 bits) para autenticação segura.

def encode_nonce(nonce: bytes) -> str:
    return base64.b64encode(nonce).decode("ascii")  # Codifica o nonce em base64 para transmissão segura.

def decode_nonce(encoded_nonce: str) -> bytes:
    return base64.b64decode(encoded_nonce)