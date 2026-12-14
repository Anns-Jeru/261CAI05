
import random

# Public parameters
p = 467
g = 2

# Private key
x = random.randint(2, p - 2)

# Public key
y = pow(g, x, p)

print("Public Key:", (p, g, y))
print("Private Key:", x)

# Encryption
m = int(input("Enter a number (1 to 466): "))

if not 0 < m < p:
    raise ValueError("Message must be between 1 and 466")

k = random.randint(2, p - 2)

c1 = pow(g, k, p)
c2 = (m * pow(y, k, p)) % p

print("Encrypted Message:", (c1, c2))

# Decryption
s = pow(c1, x, p)
s_inverse = pow(s, -1, p)

decrypted = (c2 * s_inverse) % p

print("Decrypted Message:", decrypted)

'''
OUTPUT:
Public Key: (467, 2, 42)
Private Key: 133
Enter a number (1 to 466): 66
Encrypted Message: (408, 136)
Decrypted Message: 66
'''
