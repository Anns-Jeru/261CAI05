
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

# Generate RSA keys
key = RSA.generate(2048)

private_key = key
public_key = key.publickey()

print("Public Key Generated")
print("Private Key Generated")

# Encryption
text = input("Enter plaintext: ")

cipher = PKCS1_OAEP.new(public_key)
encrypted = cipher.encrypt(text.encode())

print("Encrypted text:", encrypted.hex())

# Decryption
cipher = PKCS1_OAEP.new(private_key)
decrypted = cipher.decrypt(encrypted)

print("Decrypted text:", decrypted.decode())

'''
OUTPUT:
Public Key Generated
Private Key Generated
Enter plaintext: Hello
Encrypted text: 252d4a0f005af1de5b73313b99b61d9b1c0cf265e6fe6d1164b0d9f1bb89cee9340987197e3273b0723038bc2554b5bcd4ec6427c69d5ead27203cbad7bb39b0fead480e75e758c90dafee8c3cad95243e6879ad06af25a5e61c3be2a5232e2df16e3e6026cdca3db1ee62e4462dedbd303d351b0be77955c42a4b06f03dd0f40bcf9fb39f4ad2e0d4012cd70367f22523cdc6c84911c80797cc21b5fe33fcdf177a27af7df7fb5e22c154e7beddd36ef7a84731c2eb9d7a29ec6b26511c52b85367e4c3f342704a58d2b5784786aef3328b01ffa8ae3ab8bc981e7ed926cc76ea89933f61fca06429fea4262c68c1fcc05ca78b9a781db610222a4abee34fa1
Decrypted text: Hello
'''
