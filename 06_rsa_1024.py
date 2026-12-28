# Experiment 6: Rsa 1024
# Aim: Generate 1024-bit RSA keys and measure key generation, encryption and decryption times.
# Procedure:
# 1. Generate RSA public and private keys.
# 2. Encrypt a message with the public key using OAEP.
# 3. Decrypt using the private key and report elapsed times.

# Install the required package if it is missing.
import sys, subprocess, importlib.util
if importlib.util.find_spec('Crypto') is None:
    subprocess.check_call([sys.executable,"-m","pip","install",'pycryptodome'])


from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
from time import perf_counter

t=perf_counter()
k=RSA.generate(1024)
print("Key generation:",perf_counter()-t)

t=perf_counter()
c=PKCS1_OAEP.new(k.publickey()).encrypt(b"Hello")
print("Encryption:",perf_counter()-t)

t=perf_counter()
print("Decrypted:",PKCS1_OAEP.new(k).decrypt(c))
print("Decryption:",perf_counter()-t)
