from Crypto.Cipher import ARC4
from Crypto.Random import get_random_bytes
import sys

def encrypt_rc4(key, plaintext):
    cipher = ARC4.new(key)
    
    ciphertext = cipher.encrypt(plaintext)
    
    return ciphertext

def decrypt_rc4(key, ciphertext):
    try:
        cipher = ARC4.new(key)
        
        plaintext = cipher.decrypt(ciphertext)


        return plaintext
    except Exception as e:
        print(f"Ocorreu um erro: {e}")
        return None

key = get_random_bytes(16) 

plaintext = b'Este algoritmo (RC4) NAO eh seguro!'

print(f"Texto Original: {plaintext.decode('utf-8')}")
print(f"Chave (hex):     {key.hex()}")
print("-" * 30)

ciphertext = encrypt_rc4(key, plaintext)

print(f"Texto Cifrado (hex): {ciphertext.hex()}")
print("!! Nota: RC4 nao usa nonce nem tag de autenticacao.")
print("-" * 30)

decrypted_text_bytes = decrypt_rc4(key, ciphertext)

if decrypted_text_bytes:
    print(f"Texto Decifrado: {decrypted_text_bytes.decode('utf-8')}")

print("-" * 30)
print("Tentando descriptografar com a chave errada...")
wrong_key = get_random_bytes(16)
failed_decryption_bytes = decrypt_rc4(wrong_key, ciphertext)

print(f"Decifrado com chave errada (lixo): {failed_decryption_bytes.hex()}")
if failed_decryption_bytes != plaintext:
    print("Falha na descriptografia (esperado, pois os dados nao batem).")