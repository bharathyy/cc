from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad
import socket
import os

def AES_Encrypt(plaintext, mode_of_operation, key, iv):
    plaintext_stream = plaintext.encode("utf-8")
    mode = {"ECB": AES.MODE_ECB, "CBC": AES.MODE_CBC, "CFB": AES.MODE_CFB, "OFB": AES.MODE_OFB}[mode_of_operation]
    cipher = AES.new(key, mode, iv)
    ciphertext = cipher.encrypt(pad(plaintext_stream, AES.block_size))
    return ciphertext.hex()

# Hardcoded key and IV (must match client)
key = b'\x1f\x8b\x7c\x9a\x2e\x3f\x5d\x6b\x8c\x9d\xae\xbf\xcd\xde\xef\x0f'
iv = b'\x0a\x1b\x2c\x3d\x4e\x5f\x6a\x7b\x8c\x9d\xae\xbf\xcd\xde\xef\x0f'

def server(text_file, key, iv):
    contents = ""
    try:
        with open(text_file, 'r') as f:
            contents = f.read()
    except FileNotFoundError:
        print(f"File {text_file} not found. Creating a sample file.")
        with open(text_file, 'w') as f:
            f.write("Hello, this is a test message for AES encryption!")
        with open(text_file, 'r') as f:
            contents = f.read()
    
    ciphertext = AES_Encrypt(contents, "CBC", key, iv)
    return ciphertext

# Socket setup
host = '127.0.0.1'
port = 12345
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((host, port))
server_socket.listen(1)
print(f"Server listening on {host}:{port}...")

# Accept client connection
conn, addr = server_socket.accept()
print(f"Connected by {addr}")

# Read and encrypt file
text_file = "input.txt"
ciphertext = server(text_file, key, iv)
print(f"Ciphertext (hex): {ciphertext}")

# Send ciphertext to client
conn.sendall(ciphertext.encode('utf-8'))
print("Ciphertext sent to client")

# Close connection
conn.close()
server_socket.close()