# Experiment 8: Sha256
# Aim: Generate SHA-256 hashes and demonstrate detection of message changes.
# Procedure:
# 1. Read the original message.
# 2. Calculate SHA-256 for the original and modified message.
# 3. Compare the hashes to demonstrate data integrity checking.

import hashlib

m=input("Message: ")
h=lambda x:hashlib.sha256(x.encode()).hexdigest()

print("Original:",h(m))
print("Modified:",h(m+"!"))
print("Integrity:",h(m)==h(m+"!"))
