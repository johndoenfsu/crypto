# Experiment 3: Affine Cipher
# Aim: Perform Affine cipher encryption, decryption and frequency analysis.
# Procedure:
# 1. Read plaintext and select keys a=5 and b=8.
# 2. Encrypt using (ax+b) mod 26 and decrypt using the inverse of a.
# 3. Count ciphertext letter frequencies.

from collections import Counter

p=input("Plaintext: ").upper()
a,b=5,8

def affine(s,a,b):
    return ''.join(chr((a*(ord(x)-65)+b)%26+65)
        if 'A'<=x<='Z' else x for x in s)

c=affine(p,a,b)
i=pow(a,-1,26)

print("Encrypted:",c)
print("Decrypted:",affine(c,i,-i*b))
print("Frequency:",Counter(c.replace(" ","")))
