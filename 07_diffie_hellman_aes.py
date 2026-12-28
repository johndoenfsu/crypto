# Experiment 7: Diffie Hellman Aes
# Aim: Exchange a shared secret using Diffie-Hellman and derive an AES-128 session key.
# Procedure:
# 1. Choose public parameters and private values for two users.
# 2. Calculate public values and the shared secret.
# 3. Derive a 16-byte key using SHA-256 and encrypt/decrypt with AES-EAX.

# Install the required package if it is missing.
import sys, subprocess, importlib.util
if importlib.util.find_spec('Crypto') is None:
    subprocess.check_call([sys.executable,"-m","pip","install",'pycryptodome'])


from hashlib import sha256
from Crypto.Cipher import AES

p,g,a,b=23,5,6,15
A,B=pow(g,a,p),pow(g,b,p)
s1,s2=pow(B,a,p),pow(A,b,p)

k=lambda s:sha256(str(s).encode()).digest()[:16]
e=AES.new(k(s1),AES.MODE_EAX)
c,tag=e.encrypt_and_digest(b"Hello")

d=AES.new(k(s2),AES.MODE_EAX,nonce=e.nonce)
print("Shared secret:",s1,s2)
print("Encrypted:",c.hex())
print("Decrypted:",d.decrypt_and_verify(c,tag))
