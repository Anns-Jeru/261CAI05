
import hashlib

text = input("Enter text: ")

# MD5 Hash
md5_hash = hashlib.md5(text.encode()).hexdigest()

# SHA-256 Hash
sha256_hash = hashlib.sha256(text.encode()).hexdigest()

print("Original Text:", text)
print("MD5 Hash:", md5_hash)
print("SHA-256 Hash:", sha256_hash)

'''
OUTPUT:
Enter text: Hello
Original Text: Hello
MD5 Hash: 8b1a9953c4611296a827abf8c47804d7
SHA-256 Hash: 185f8db32271fe25f561a6fc938b2e264306ec304eda518007d1764826381969
'''
