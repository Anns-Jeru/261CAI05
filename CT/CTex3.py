
def encrypt(text):
    rail1 = ""
    rail2 = ""

    for i in range(len(text)):
        if i % 2 == 0:
            rail1 += text[i]
        else:
            rail2 += text[i]

    return rail1 + rail2


def decrypt(cipher):
    mid = (len(cipher) + 1) // 2
    rail1 = cipher[:mid]
    rail2 = cipher[mid:]

    result = ""
    for i in range(len(rail1)):
        result += rail1[i]
        if i < len(rail2):
            result += rail2[i]

    return result


text = input("Enter plaintext: ")

encrypted = encrypt(text)
print("Encrypted text:", encrypted)

decrypted = decrypt(encrypted)
print("Decrypted text:", decrypted)

'''
OUTPUT:
Enter plaintext: Hello
Encrypted text: Hloel
Decrypted text: Hello
'''
