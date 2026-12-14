def encrypt(text, key):
    result = ""
    for ch in text:
        if ch.isupper():
            result += chr((ord(ch) - 65 + key) % 26 + 65)
        elif ch.islower():
            result += chr((ord(ch) - 97 + key) % 26 + 97)
        else:
            result += ch
    return result


def decrypt(text, key):
    return encrypt(text, -key)


text = input("Enter plaintext: ")
key = int(input("Enter key: "))

encrypted = encrypt(text, key)
print("Encrypted text:", encrypted)

decrypted = decrypt(encrypted, key)
print("Decrypted text:", decrypted)

'''
OUTPUT:
Enter plaintext: Hello
Enter key: 6
Encrypted text: Nkrru
Decrypted text: Hello
'''
