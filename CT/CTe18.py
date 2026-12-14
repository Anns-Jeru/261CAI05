
print("===== SSL/TLS HANDSHAKE SIMULATION =====")

# Step 1
print("\n1. Client Hello")
print("Client sends supported TLS version and cipher suites.")

# Step 2
print("\n2. Server Hello")
print("Server selects TLS version and cipher suite.")

# Step 3
print("\n3. Server Certificate")
print("Server sends its digital certificate.")

# Step 4
print("\n4. Certificate Verification")
print("Client verifies the server certificate.")

# Step 5
print("\n5. Key Exchange")
print("Client and server establish shared session keys.")

# Step 6
print("\n6. Finished Messages")
print("Both parties verify the handshake transcript.")

# Step 7
print("\n7. Secure Communication")
print("Encrypted communication begins.")

print("\n===== TLS HANDSHAKE COMPLETED =====")

'''
OUTPUT:
===== SSL/TLS HANDSHAKE SIMULATION =====

1. Client Hello
Client sends supported TLS version and cipher suites.

2. Server Hello
Server selects TLS version and cipher suite.

3. Server Certificate
Server sends its digital certificate.

4. Certificate Verification
Client verifies the server certificate.

5. Key Exchange
Client and server establish shared session keys.

6. Finished Messages
Both parties verify the handshake transcript.

7. Secure Communication
Encrypted communication begins.

===== TLS HANDSHAKE COMPLETED =====
'''
