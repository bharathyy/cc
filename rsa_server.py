import math
import socket
import os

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

def prime_factorization(n):
    factors = []
    if n <= 0:
        return []
    while n % 2 == 0:
        factors.append(2)
        n //= 2
    for i in range(3, math.isqrt(n) + 1, 2):
        while n % i == 0:
            factors.append(i)
            n //= i
    if n > 2:
        factors.append(n)
    return factors

# RSA parameters
p = 61  # First prime number
q = 53  # Second prime number
n = p * q  # Modulus: n = p * q = 3233
phi = (p - 1) * (q - 1)  # Euler's totient: phi = (p-1)(q-1) = 3120
e = find_public(phi)  # Public exponent (e.g., 7)
d = mul_inv(e, phi)  # Private exponent (e.g., 223)

# Verify prime factorization
print(f"Prime factors of n={n}: {prime_factorization(n)}")
print(f"Public key (e, n): ({e}, {n})")
print(f"Private key (d, n): ({d}, {n})")

def rsa_encrypt_text(text):
    ciphertexts = []
    for char in text:
        m = ord(char)  # Convert character to ASCII
        if m >= n:
            raise ValueError(f"Character {char} too large for modulus")
        ciphertext = pow(m, e, n)  # Encrypt: c = m^e mod n
        ciphertexts.append(ciphertext)
    return ciphertexts

def server(text_file):
    contents = ""
    try:
        with open(text_file, 'r') as f:
            contents = f.read()
    except FileNotFoundError:
        print(f"File {text_file} not found. Creating a sample file.")
        with open(text_file, 'w') as f:
            f.write("Hello, this is a test message for RSA encryption!")
        with open(text_file, 'r') as f:
            contents = f.read()
    
    ciphertexts = rsa_encrypt_text(contents)
    # Convert ciphertexts to a space-separated string
    ciphertext_str = " ".join(str(c) for c in ciphertexts)
    return ciphertext_str

# Socket setup
host = '127.0.0.1'
port = 12345
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  # Allow port reuse
server_socket.bind((host, port))
server_socket.listen(1)
print(f"Server listening on {host}:{port}...")

# Accept client connection
conn, addr = server_socket.accept()
print(f"Connected by {addr}")

# Read and encrypt file
text_file = "input.txt"
ciphertext_str = server(text_file)
print(f"Ciphertext: {ciphertext_str}")

# Send ciphertext to client
conn.sendall(ciphertext_str.encode('utf-8'))
print("Ciphertext sent to client")

# Close connection
conn.close()
server_socket.close()