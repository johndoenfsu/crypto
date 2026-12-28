# Experiment 11: Identity Based Encryption
# Aim: Demonstrate basic pairing-based identity encryption using an email address.
# Procedure:
# 1. Generate a master secret and hash the email identity to a curve point.
# 2. Derive the identity private key and an ephemeral public point.
# 3. Use bilinear pairing to derive matching AES keys; encrypt and verify/decrypt.
# 4. Observe that the email identifies the recipient without an individual public-key certificate.

# Install the required package if it is missing.
import sys, subprocess, importlib.util
if importlib.util.find_spec('Crypto') is None:
    subprocess.check_call([sys.executable,"-m","pip","install",'pycryptodome'])

# Install the required package if it is missing.
import sys, subprocess, importlib.util
if importlib.util.find_spec('py_ecc') is None:
    subprocess.check_call([sys.executable,"-m","pip","install",'py-ecc'])


from py_ecc.optimized_bls12_381 import *
from py_ecc.bls.hash_to_curve import hash_to_G2
from hashlib import sha256
from secrets import randbelow
from Crypto.Cipher import AES

s,r=[randbelow(curve_order-1)+1 for _ in range(2)]
Q=hash_to_G2(b"user@gmail.com",b"IBE",sha256)

P=multiply(G1,s)
D=multiply(Q,s)
U=multiply(G1,r)

def key(x):
    return sha256(str(x).encode()).digest()[:16]

a=AES.new(key(pairing(Q,multiply(P,r))),AES.MODE_EAX)
c,tag=a.encrypt_and_digest(b"Hello")
b=AES.new(key(pairing(D,U)),AES.MODE_EAX,nonce=a.nonce)

print("Encrypted:",c.hex())
print("Decrypted:",b.decrypt_and_verify(c,tag))
