# Experiment 12: Homomorphic Encryption
# Aim: Demonstrate addition on encrypted values using Paillier encryption.
# Procedure:
# 1. Generate a Paillier key pair.
# 2. Encrypt two numbers and add the encrypted values.
# 3. Decrypt the result to verify the sum.

# Install the required package if it is missing.
import sys, subprocess, importlib.util
if importlib.util.find_spec('phe') is None:
    subprocess.check_call([sys.executable,"-m","pip","install",'phe'])


from phe import paillier

pub,priv=paillier.generate_paillier_keypair()
a,b=pub.encrypt(10),pub.encrypt(20)
c=a+b

print("Decrypted addition:",priv.decrypt(c))
