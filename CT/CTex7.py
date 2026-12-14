
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad

key = get_random_bytes(16)

def encrypt_file(filename):
    with open(filename, "rb") as file:
        data = file.read()

    cipher = AES.new(key, AES.MODE_CBC)
    encrypted = cipher.encrypt(pad(data, 16))

    with open(filename + ".enc", "wb") as file:
        file.write(cipher.iv + encrypted)

    print("File encrypted successfully!")


def decrypt_file(filename):
    with open(filename, "rb") as file:
        data = file.read()

    iv = data[:16]
    encrypted = data[16:]

    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted = unpad(cipher.decrypt(encrypted), 16)

    with open("decrypted_" + filename[:-4], "wb") as file:
        file.write(decrypted)

    print("File decrypted successfully!")


filename = input("Enter file name: ")

encrypt_file(filename)
decrypt_file(filename + ".enc")

'''
OUTPUT:
Enter file name: Hello.txt
File encrypted successfully!
File decrypted successfully!

'''
