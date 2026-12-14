
from Crypto.PublicKey import RSA
from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.Random import get_random_bytes

# Generate receiver's RSA keys
receiver_key = RSA.generate(2048)
public_key = receiver_key.publickey()

filename = input("Enter file name to transfer: ")

# Read file
with open(filename, "rb") as f:
    data = f.read()

# Generate AES session key
aes_key = get_random_bytes(16)

# Encrypt file using AES-GCM
aes = AES.new(aes_key, AES.MODE_GCM)
ciphertext, tag = aes.encrypt_and_digest(data)

# Encrypt AES key using RSA
rsa_cipher = PKCS1_OAEP.new(public_key)
encrypted_key = rsa_cipher.encrypt(aes_key)

print("File encrypted and transferred securely!")

# Receiver decrypts AES key
rsa_decrypt = PKCS1_OAEP.new(receiver_key)
decrypted_key = rsa_decrypt.decrypt(encrypted_key)

# Decrypt file
aes_decrypt = AES.new(
    decrypted_key, AES.MODE_GCM, nonce=aes.nonce
)

decrypted_data = aes_decrypt.decrypt_and_verify(
    ciphertext, tag
)

# Save received file
with open("received_" + filename, "wb") as f:
    f.write(decrypted_data)

print("File received and decrypted successfully!")

'''
OUTPUT:
Enter file name to transfer: Hello.txt
File encrypted and transferred securely!
File received and decrypted successfully!
'''
