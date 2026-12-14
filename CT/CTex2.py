
import string

plain = string.ascii_uppercase
cipher = "QWERTYUIOPASDFGHJKLZXCVBNM"

def encrypt(text):
    result = ""
    for ch in text.upper():
        if ch in plain:
            result += cipher[plain.index(ch)]
        else:
            result += ch
    return result


def decrypt(text):
    result = ""
    for ch in text.upper():
        if ch in cipher:
            result += plain[cipher.index(ch)]
        else:
            result += ch
    return result


text = input("Enter plaintext: ")

encrypted = encrypt(text)
print("Encrypted text:", encrypted)

decrypted = decrypt(encrypted)
print("Decrypted text:", decrypted)

'''
OUTPUT:
Enter plaintext: Hello
Encrypted text: ITSSG
Decrypted text: HELLO

'''
