
from Crypto.PublicKey import RSA
from Crypto.Signature import pkcs1_15
from Crypto.Hash import SHA256

# Generate RSA keys
key = RSA.generate(2048)

private_key = key
public_key = key.publickey()

message = input("Enter message: ").encode()

# Create digital signature
hash_value = SHA256.new(message)

signature = pkcs1_15.new(private_key).sign(hash_value)

print("Digital Signature:", signature.hex())

# Verify digital signature
try:
    pkcs1_15.new(public_key).verify(
        SHA256.new(message),
        signature
    )
    print("Signature Verified Successfully!")
except (ValueError, TypeError):
    print("Signature Verification Failed!")

'''
OUTPUT:

Enter message: Hello
Digital Signature: 4754ed7bc2395abcd3adc51d833d7b30951c5a1e125b9aaecfadf3fd9ad5b2c1f4e989e873c2f65afe22b211264b1ad5ac29c327597a123721c1528fa5528decce438f4b034fa674b41818c76d53b5de219dbc423a75106c5e4cdd7473fe930564cee04dcaa3f2b7875f3b4a08ebb08c505898a155dfbf6816711a723467d10036b380aee1ede57be2fc0cc7bfc1411b57a4f9469527c913b17a089bc5d39abb8fa27bd33589872dfcd0fad27c12ff8a8295c92dc063346e8539e65440c963e1112c7b3458de9ed7947fe6f2e04c598428cf9007861b7c6be3a6429767dcb771a79078813f73d4f8e526105b1f0ce98626984fa8b9f27ab15f343a5900c94b33
Signature Verified Successfully!
'''
