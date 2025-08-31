import math
import socket

def gcd(a, b):
    while b:
        a, b = b, a % b
    if a < 0:
        a = -a
    return a

def mul_inv(e, phi):
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d
    return None

def find_public(phi):
    for e in range(2, phi):  # Start from 2 to avoid e=1
        if gcd(e, phi) == 1:
            return e
    return None

# RSA parameters (must match server)
p = 61
q = 53
n = p * q  # n = 3233
phi = (p - 1) * (q - 1)  # phi = 3120
e = find_public(phi)  # e = 7
d = mul_inv(e, phi)  # d = 223

def rsa_decrypt_text(ciphertexts):
    plaintext = ""
    for c in ciphertexts:
        m = pow(int(c), d, n)  # Decrypt: m = c^d mod n
        plaintext += chr(m) if m < 128 else str(m)
    return plaintext

def client(ciphertext_str):
    # Split space-separated ciphertexts
    ciphertexts = ciphertext_str.split()
    plaintext = rsa_decrypt_text(ciphertexts)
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
    ciphertext_str = client_socket.recv(4096).decode('utf-8')
    print(f"Received ciphertext: {ciphertext_str}")

    # Decrypt
    plaintext = client(ciphertext_str)
    print(f"Decrypted plaintext: {plaintext}")

except ConnectionRefusedError:
    print("Connection failed. Ensure the server is running.")
except Exception as e:
    print(f"Client error: {e}")
finally:
    client_socket.close()