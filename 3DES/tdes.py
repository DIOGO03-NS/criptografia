from Crypto.Cipher import DES3
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
import base64
import os

BLOCK_SIZE = DES3.block_size
key = b'MinhaChaveSecretaDe24Bytes!'

def encrypt_3des(plaintext_str, key):
    try:
        plaintext_bytes = plaintext_str.encode('utf-8')
        cipher = DES3.new(key, DES3.MODE_CBC)
        iv = cipher.iv
        padded_data = pad(plaintext_bytes, BLOCK_SIZE)

        ciphertext = cipher.encrypt(padded_data)

        return iv, ciphertext

    except Exception as e:
        print(f"Erro ao criptografar: {e}")
        return None, None

def decrypt_3des(iv, ciphertext, key):
    try:
        decipher = DES3.new(key, DES3.MODE_CBC, iv=iv)
        
        decrypted_padded_data = decipher.decrypt(ciphertext)

        original_data_bytes = unpad(decrypted_padded_data, BLOCK_SIZE)

        return original_data_bytes.decode('utf-8')

    except (ValueError, KeyError):
        print("Erro: Chave incorreta ou dados corrompidos.")
        return None
    except Exception as e:
        print(f"Erro ao descriptografar: {e}")
        return None

mensagem_original = "Olá, mundo! Esta é uma mensagem secreta."

print(f"Mensagem Original: {mensagem_original}")
print(f"Chave usada (bytes): {key.decode('utf-8')}")
print("-" * 30)

iv, ciphertext = encrypt_3des(mensagem_original, key)

if iv and ciphertext:
    iv_b64 = base64.b64encode(iv).decode('utf-8')
    ciphertext_b64 = base64.b64encode(ciphertext).decode('utf-8')

    print(f"IV (em Base64):         {iv_b64}")
    print(f"Texto Cifrado (em Base64): {ciphertext_b64}")
    print("-" * 30)


    try:
        iv_para_decifrar = base64.b64decode(iv_b64)
        ciphertext_para_decifrar = base64.b64decode(ciphertext_b64)

        mensagem_decifrada = decrypt_3des(iv_para_decifrar, ciphertext_para_decifrar, key)

        if mensagem_decifrada:
            print(f"Mensagem Decifrada: {mensagem_decifrada}")

            assert mensagem_original == mensagem_decifrada
            print("\nSucesso! A mensagem original e a decifrada são idênticas.")

    except Exception as e:
        print(f"Erro ao decodificar Base64: {e}")