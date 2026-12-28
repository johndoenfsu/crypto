# Experiment 13: Rsa Blind Signature
# Aim: Demonstrate RSA message blinding, blind signing and signature verification.
# Procedure:
# 1. Generate RSA keys and a random invertible blinding factor.
# 2. Blind the message hash and sign the blinded value.
# 3. Unblind the signature and verify it with the public exponent.

# Install the required package if it is missing.
import sys, subprocess, importlib.util
if importlib.util.find_spec('Crypto') is None:
    subprocess.check_call([sys.executable,"-m","pip","install",'pycryptodome'])


from Crypto.PublicKey import RSA
from hashlib import sha256
from secrets import randbelow
from math import gcd

k=RSA.generate(1024)
n,e,d=k.n,k.e,k.d
m=int.from_bytes(sha256(b"Hello").digest(),"big")

r=randbelow(n-2)+2
while gcd(r,n)!=1: r=randbelow(n-2)+2

b=m*pow(r,e,n)%n
s=pow(b,d,n)
u=s*pow(r,-1,n)%n

print("Verified:",pow(u,e,n)==m)
