# Experiment 1: Mathematical Primitives
# Aim: Implement modular arithmetic, the Euclidean algorithm, prime generation and modular inverse.
# Procedure:
# 1. Calculate modular sum, difference and product.
# 2. Find the GCD using repeated remainders.
# 3. Generate primes and calculate the modular inverse.

a,b,m = 17,5,26
print("Modular:", (a+b)%m,(a-b)%m,(a*b)%m)

def gcd(a,b):
    while b: a,b=b,a%b
    return a

print("GCD:",gcd(a,b))
print("Primes:",[n for n in range(2,50)
    if all(n%i for i in range(2,int(n**0.5)+1))])
print("Inverse:",pow(a,-1,m))
