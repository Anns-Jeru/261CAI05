
import hmac
import hashlib

key = b'mysecretkey'

message = input("Enter message: ").encode()

# Generate HMAC
generated_hmac = hmac.new(
    key,
    message,
    hashlib.sha256
).hexdigest()

print("Generated HMAC:", generated_hmac)

# Verify HMAC
received_hmac = input("Enter HMAC to verify: ")

if hmac.compare_digest(generated_hmac, received_hmac):
    print("HMAC Verification Successful!")
else:
    print("HMAC Verification Failed!")

'''
OUTPUT:
Enter message: Hello
Generated HMAC: 362a60a6ef4e35f9559304a6b5372b070c97ba33cb4a747503c9c58b5c85e6db
Enter HMAC to verify: 362a60a6ef4e35f9559304a6b5372b070c97ba33cb4a747503c9c58b5c85e6db
HMAC Verification Successful!
'''
