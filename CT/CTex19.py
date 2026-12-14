
from Crypto.PublicKey import RSA
from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256
from Crypto.Random import get_random_bytes

# Generate Alice's RSA keys
alice_key = RSA.generate(2048)
alice_private = alice_key
alice_public = alice_key.publickey()

# Generate Bob's RSA keys
bob_key = RSA.generate(2048)
bob_private = bob_key
bob_public = bob_key.publickey()

# Alice enters message
message = input("Alice: Enter message: ").encode()

# Step 1: Generate AES key
aes_key = get_random_bytes(16)

# Step 2: Encrypt message using AES-GCM
aes = AES.new(aes_key, AES.MODE_GCM)
ciphertext, tag = aes.encrypt_and_digest(message)

# Step 3: Encrypt AES key using Bob's RSA public key
rsa_cipher = PKCS1_OAEP.new(bob_public)
encrypted_key = rsa_cipher.encrypt(aes_key)

# Step 4: Alice creates digital signature
hash_value = SHA256.new(message)
signature = pkcs1_15.new(alice_private).sign(hash_value)

print("\nMessage encrypted successfully!")
print("Encrypted Message:", ciphertext.hex())
print("Encrypted AES Key:", encrypted_key.hex())
print("Digital Signature:", signature.hex())

# ==========================
# Bob receives the message
# ==========================

# Step 5: Bob decrypts AES key
rsa_decrypt = PKCS1_OAEP.new(bob_private)
decrypted_key = rsa_decrypt.decrypt(encrypted_key)

# Step 6: Bob decrypts message
aes_decrypt = AES.new(
    decrypted_key,
    AES.MODE_GCM,
    nonce=aes.nonce
)

decrypted_message = aes_decrypt.decrypt_and_verify(
    ciphertext, tag
)

# Step 7: Verify Alice's digital signature
try:
    pkcs1_15.new(alice_public).verify(
        SHA256.new(decrypted_message),
        signature
    )

    print("\nBob: Message received successfully!")
    print("Decrypted Message:", decrypted_message.decode())
    print("Digital Signature: Verified")
    print("Message Integrity: Verified")

except (ValueError, TypeError):
    print("Signature Verification Failed!")


'''
OUTPUT:
Alice: Enter message: Hello Bob

Message encrypted successfully!
Encrypted Message: 3c08468f19bcb9bdcb
Encrypted AES Key: 1f6181635bc5df62b209a72f81d5f639d7211abce8a727fc741683b6b820bbb4c76f107790c357cc23ece56a0201d2123b938298ad7dfc8ec6392ab9e5db778683dc217162969aae5ef715baaa24506c559e37ff290166039c025435a903a7bdb401a8fecc1a6c26c4f55b1a60e935b225399ebd041e5e5aec3744056d626344d97c260ccc351ec711d0496af2ea0d0dbb87fdd87ca0a86ea93c699ad48932f70cd508c594dcbb01f41e560d1cf2a094545bc3d407223bfc433cda2505804a93b801d3b21c72e9d910f4381b669b571d20dfd79f22a4d45fb4d401f81e4d9fd9f174a478977ed10f22ee2cb66d1726c43b08f3abf6393480e9a4290275d5d741
Digital Signature: 208564385c88a7a56eecbff100cd0979d100cab8c37e2f15d37d0028b961e5f9b2d354b5c8a65474cde90a10a6b3f6272cc6b0cda66d953c37bc94b411d78fa85411fb2cdd8eff3584b4e9e5cf5b3b844af22d8899d0565a95e76c9678b83846b8baf1842bd9f6d7e3028d43b1f1c012084d2d100c9d30eb7ca4345226c9baf5249435b783339a744d6e0afa1d5cc8b07ed7dec1eeaa8f2b18ac5b10298c8455718e5d6a9e9ad35aed5dabf95419f6e952c0a188f4f7575c0742d09969000ff2a9565649e2cc41027ee53c1ef126ac2af8578e323db9e8b111b74a3792ca36a8185aaa5f59d84a1370ba2726f522645d02ea5d87106237c49ccf359f7010679a

Bob: Message received successfully!
Decrypted Message: Hello Bob
Digital Signature: Verified
Message Integrity: Verified
'''
