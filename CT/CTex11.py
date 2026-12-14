
from Crypto.PublicKey import ECC
from Crypto.Protocol.DH import key_agreement
from Crypto.Hash import SHA256
from Crypto.Protocol.KDF import HKDF

# Generate Alice's ECC key pair
alice_private = ECC.generate(curve='P-256')
alice_public = alice_private.public_key()

# Generate Bob's ECC key pair
bob_private = ECC.generate(curve='P-256')
bob_public = bob_private.public_key()

print("Alice Public Key:")
print(alice_public.export_key(format='PEM'))

print("Bob Public Key:")
print(bob_public.export_key(format='PEM'))

# Generate shared secret
alice_secret = key_agreement(
    static_priv=alice_private,
    static_pub=bob_public,
    kdf=lambda x: HKDF(x, 16, b'', SHA256)
)

bob_secret = key_agreement(
    static_priv=bob_private,
    static_pub=alice_public,
    kdf=lambda x: HKDF(x, 16, b'', SHA256)
)

print("Alice Shared Secret:", alice_secret.hex())
print("Bob Shared Secret:", bob_secret.hex())

print("ECC Key Exchange Successful:",
      alice_secret == bob_secret)

'''
OUTPUT:
Alice Public Key:
-----BEGIN PUBLIC KEY-----
MFkwEwYHKoZIzj0CAQYIKoZIzj0DAQcDQgAEBC2Sa2BPqzupVhVCmTQUAjAjCTyf
0Zdq8bh1LaiVfcJHrhRLO2fW7UHIeUwSbL7NPOOXdKtjsg2slatr3Ysgeg==
-----END PUBLIC KEY-----
Bob Public Key:
-----BEGIN PUBLIC KEY-----
MFkwEwYHKoZIzj0CAQYIKoZIzj0DAQcDQgAEd5lSwg0Y+LeN4mI/WvuYQJLObMTL
dmk/jOLUE+R/ix9M8Z8ejgcM4JYvyrTE4/QXwE6hZbGzyp6tut9aM/52+g==
-----END PUBLIC KEY-----
Alice Shared Secret: d5f0f9123b0841f4f7e92f461ad7205a
Bob Shared Secret: d5f0f9123b0841f4f7e92f461ad7205a
ECC Key Exchange Successful: True
'''
