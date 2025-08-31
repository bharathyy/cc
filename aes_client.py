from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
import socket

def AES_decrypt(ciphertext, mode_of_operation, key, iv):
    ciphertext_stream = bytes.fromhex(ciphertext)
    mode = {"ECB": AES.MODE_ECB, "CBC": AES.MODE_CBC, "CFB": AES.MODE_CFB, "OFB": AES.MODE_OFB}[mode_of_operation]
    cipher = AES.new(key, mode, iv)
    plaintext = unpad(cipher.decrypt(ciphertext_stream), AES.block_size)
    return plaintext.decode('utf-8')

# Hardcoded key and IV (must match server)
key = b'\x1f\x8b\x7c\x9a\x2e\x3f\x5d\x6b\x8c\x9d\xae\xbf\xcd\xde\xef\x0f'
iv = b'\x0a\x1b\x2c\x3d\x4e\x5f\x6a\x7b\x8c\x9d\xae\xbf\xcd\xde\xef\x0f'

def client(ciphertext, key, iv):
    plaintext = AES_decrypt(ciphertext, "CBC", key, iv)
    return plaintext

# Socket setup
host = '127.0.0.1'
port = 12345
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to server
try:
    client_socket.connect((host, port))
    print(f"Connected to server at {host}:{port}")

    # Receive ciphertext
    ciphertext,mode = client_socket.recv(4096).decode('utf-8')
    print(f"Received ciphertext (hex): {ciphertext}")

    # Decrypt
    plaintext = client(ciphertext, key, iv)
    print(f"Decrypted plaintext: {plaintext}")

except ConnectionRefusedError:
    print("Connection failed. Ensure the server is running.")
finally:
    client_socket.close()