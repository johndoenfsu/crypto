# Experiment 9: Hmac
# Aim: Generate an HMAC and verify authenticity and integrity of messages.
# Procedure:
# 1. Choose a shared secret key and message.
# 2. Calculate the HMAC using SHA-256.
# 3. Compare the MAC for the original and modified messages.

import hmac

k=b"secret"
m=b"Hello"

mac=lambda x:hmac.digest(k,x,"sha256")
s=mac(m)

print("MAC:",s.hex())
print("Valid:",hmac.compare_digest(s,mac(m)))
print("Tampered:",hmac.compare_digest(s,mac(b"Hi")))
