
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes

key = get_random_bytes(16)

def encrypt(text):
    cipher = AES.new(key, AES.MODE_CBC)
    encrypted = cipher.encrypt(pad(text.encode(), AES.block_size))
    return cipher.iv, encrypted


def decrypt(iv, encrypted):
    cipher = AES.new(key, AES.MODE_CBC, iv=iv)
    decrypted = unpad(
        cipher.decrypt(encrypted), AES.block_size
    )
    return decrypted.decode()


text = input("Enter plaintext: ")

iv, encrypted = encrypt(text)

print("AES Key:", key.hex())
print("Encrypted text:", encrypted.hex())

decrypted = decrypt(iv, encrypted)
print("Decrypted text:", decrypted)

'''
OUTPUT:
Enter plaintext: Hello
AES Key: 6b3f44a802ae6d4e7e4ba79927c4ad38
Encrypted text: 9650312e4040349fbebe4ad90cd8aa91
Decrypted text: Hello
'''
