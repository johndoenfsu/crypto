# Experiment 10: Rsa Digital Signature
# Aim: Generate and verify an RSA digital signature using SHA-256.
# Procedure:
# 1. Generate an RSA key pair and hash the document (sample text).
# 2. Sign the hash with the private key.
# 3. Verify the signature with the public key.

# Install the required package if it is missing.
import sys, subprocess, importlib.util
if importlib.util.find_spec('Crypto') is None:
    subprocess.check_call([sys.executable,"-m","pip","install",'pycryptodome'])


from Crypto.PublicKey import RSA
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256

k=RSA.generate(1024)
h=SHA256.new(b"Hello World")
s=pkcs1_15.new(k).sign(h)

try:
    pkcs1_15.new(k.publickey()).verify(h,s)
    print("Valid signature")
except ValueError:
    print("Invalid signature")
