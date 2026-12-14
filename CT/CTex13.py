
from Crypto.Hash import CMAC
from Crypto.Cipher import AES

# Secret key
key = b'0123456789abcdef'

message = input("Enter message: ").encode()

# Generate MAC
mac = CMAC.new(key, ciphermod=AES)
mac.update(message)

tag = mac.digest()

print("Generated MAC:", tag.hex())

# Verify MAC
verify = CMAC.new(key, ciphermod=AES)
verify.update(message)

try:
    verify.verify(tag)
    print("MAC Verification Successful!")
except ValueError:
    print("MAC Verification Failed!")

'''
OUTPUT:

Enter message: Hello
Generated MAC: 071782ca9f159165613a77c3e66a734e
MAC Verification Successful!
'''
