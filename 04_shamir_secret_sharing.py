# Experiment 4: Shamir Secret Sharing
# Aim: Split a secret into n shares and reconstruct it using t shares.
# Procedure:
# 1. Choose a prime field, secret, threshold and random polynomial.
# 2. Evaluate the polynomial to generate five shares.
# 3. Use Lagrange interpolation on three shares to recover the secret.

from secrets import randbelow

s,p,t,n=123,2089,3,5
a=[s]+[randbelow(p) for _ in range(t-1)]
shares=[(x,sum(v*x**i for i,v in enumerate(a))%p)
        for x in range(1,n+1)]
print("Shares:",shares)

S=shares[:t]
r=0
for x,y in S:
    for X,Y in S:
        if X!=x:
            y=y*(-X)*pow(x-X,-1,p)%p
    r=(r+y)%p

print("Secret:",r)
