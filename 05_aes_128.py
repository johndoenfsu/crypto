# Experiment 5: Aes 128
# Aim: Encrypt and decrypt a text file using AES-128 and measure execution times.
# Procedure:
# 1. Create an input file if missing and generate a 16-byte key.
# 2. Encrypt with AES-EAX and save the nonce, tag and ciphertext.
# 3. Read the encrypted file, verify and decrypt it, then save the plaintext and report timings.

# Install the required package if it is missing.
import sys, subprocess, importlib.util
if importlib.util.find_spec('Crypto') is None:
    subprocess.check_call([sys.executable,"-m","pip","install",'pycryptodome'])


from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from time import perf_counter
from pathlib import Path

if not Path("input.txt").exists():
    open("input.txt","w").write("Hello World")

k=get_random_bytes(16)
p=open("input.txt","rb").read()

t=perf_counter()
a=AES.new(k,AES.MODE_EAX)
c,tag=a.encrypt_and_digest(p)
print("Encryption time:",perf_counter()-t)
open("encrypted.bin","wb").write(a.nonce+tag+c)

t=perf_counter()
data=open("encrypted.bin","rb").read()
b=AES.new(k,AES.MODE_EAX,nonce=data[:16])
d=b.decrypt_and_verify(data[32:],data[16:32])
print("Decryption time:",perf_counter()-t)
open("decrypted.txt","wb").write(d)
print("Decrypted:",d.decode())
