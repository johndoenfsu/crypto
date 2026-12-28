# Experiment 2: Caesar Cipher
# Aim: Encrypt and decrypt plaintext using Caesar cipher and demonstrate brute force.
# Procedure:
# 1. Read plaintext and shift key.
# 2. Shift each letter for encryption and reverse the shift for decryption.
# 3. Try all 26 keys to inspect candidate plaintexts.

def caesar(s,k):
    return ''.join(chr((ord(c)-65+k)%26+65)
        if 'A'<=c<='Z' else c for c in s.upper())

p=input("Plaintext: ")
k=int(input("Key: "))
c=caesar(p,k)

print("Encrypted:",c)
print("Decrypted:",caesar(c,-k))

for i in range(26):
    print(i,caesar(c,-i))
