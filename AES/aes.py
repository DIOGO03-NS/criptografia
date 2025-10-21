from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import sys

def encrypt_aes(key, plaintext):
    cipher = AES.new(key, AES.MODE_EAX)
    nonce = cipher.nonce
    ciphertext, tag = cipher.encrypt_and_digest(plaintext)
    
    return nonce, ciphertext, tag


def decrypt_aes(key, nonce, ciphertext, tag):
    try:
        cipher = AES.new(key, AES.MODE_EAX, nonce=nonce)
        plaintext = cipher.decrypt_and_verify(ciphertext, tag)
        return plaintext
    except ValueError:
        print("Erro: A chave está incorreta ou os dados foram corrompidos.")
        return None
    

key = get_random_bytes(32)


plaintext = b'AES eh o padrao moderno e muito seguro!'

print(f"Texto Original: {plaintext.decode('utf-8')}")
print(f"Chave (hex):     {key.hex()}")
print("-" * 30)

nonce, ciphertext, tag = encrypt_aes(key, plaintext)

print(f"Nonce (hex):      {nonce.hex()}")
print(f"Texto Cifrado (hex): {ciphertext.hex()}")
print(f"Tag (hex):        {tag.hex()}")
print("-" * 30)

decrypted_text_bytes = decrypt_aes(key, nonce, ciphertext, tag)

if decrypted_text_bytes:
    print(f"Texto Decifrado: {decrypted_text_bytes.decode('utf-8')}")

print("-" * 30)
print("Tentando descriptografar com a chave errada...")
wrong_key = get_random_bytes(32)
failed_decryption = decrypt_aes(wrong_key, nonce, ciphertext, tag)
if failed_decryption is None:
    print("Falha na descriptografia (esperado).")