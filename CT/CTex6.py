
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes

key = get_random_bytes(16)
text = input("Enter plaintext: ").encode()

# ECB Mode
ecb = AES.new(key, AES.MODE_ECB)
ecb_encrypted = ecb.encrypt(pad(text, 16))

print("\nECB Encrypted:", ecb_encrypted.hex())

ecb_decrypt = AES.new(key, AES.MODE_ECB)
ecb_plain = unpad(ecb_decrypt.decrypt(ecb_encrypted), 16)

print("ECB Decrypted:", ecb_plain.decode())


# CBC Mode
iv = get_random_bytes(16)
cbc = AES.new(key, AES.MODE_CBC, iv)
cbc_encrypted = cbc.encrypt(pad(text, 16))

print("\nCBC Encrypted:", cbc_encrypted.hex())

cbc_decrypt = AES.new(key, AES.MODE_CBC, iv)
cbc_plain = unpad(cbc_decrypt.decrypt(cbc_encrypted), 16)

print("CBC Decrypted:", cbc_plain.decode())

'''
OUTPUT:
Enter plaintext: Hello

ECB Encrypted: 270231285c65a26339c1c9b07c56ce4e
ECB Decrypted: Hello

CBC Encrypted: 65114b955e371dbc4bdd8a66297f5853
CBC Decrypted: Hello
'''
