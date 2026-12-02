# Área de testes para o protocolo de comunicação e autenticação

from shared.auth import generate_hmac
import hmac

secret_a = b'secret_key_a'
secret_b = b'secret_key_b'

nonce_a = b'nonce_original'
nonce_b = b'nonce_diferente'

signature_a = generate_hmac(secret_a, nonce_a)
signature_b = generate_hmac(secret_a, nonce_a)
signature_c = generate_hmac(secret_b, nonce_a)
signature_d = generate_hmac(secret_a, nonce_b)

print("Assinatura A:", hmac.compare_digest(signature_a, signature_b))  # Deve ser True, pois as assinaturas são iguais
print("Assinatura B:", hmac.compare_digest(signature_a, signature_c))  # Deve ser False, pois as assinaturas são diferentes
print("Assinatura C:", hmac.compare_digest(signature_a, signature_d))  # Deve ser False, pois as assinaturas são diferentes