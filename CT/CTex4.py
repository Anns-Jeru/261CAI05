
from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad

key = b'8bytekey'

def encrypt(text):
    cipher = DES.new(key, DES.MODE_ECB)
    encrypted = cipher.encrypt(pad(text.encode(), 8))
    return encrypted


def decrypt(encrypted):
    cipher = DES.new(key, DES.MODE_ECB)
    decrypted = unpad(cipher.decrypt(encrypted), 8)
    return decrypted.decode()


text = input("Enter plaintext: ")

encrypted = encrypt(text)
print("Encrypted text:", encrypted.hex())

decrypted = decrypt(encrypted)
print("Decrypted text:", decrypted)

'''
OUTPUT:
Enter plaintext: Hello
Encrypted text: 084ea7af3dff71cb
Decrypted text: Hello
'''
