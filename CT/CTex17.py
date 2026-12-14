
from cryptography import x509
from cryptography.x509.oid import NameOID
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from datetime import datetime, timedelta, timezone

# Generate CA private key
ca_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

# Generate CA certificate
ca_name = x509.Name([
    x509.NameAttribute(NameOID.COMMON_NAME, "My Certificate Authority")
])

ca_cert = (
    x509.CertificateBuilder()
    .subject_name(ca_name)
    .issuer_name(ca_name)
    .public_key(ca_key.public_key())
    .serial_number(x509.random_serial_number())
    .not_valid_before(datetime.now(timezone.utc))
    .not_valid_after(datetime.now(timezone.utc) + timedelta(days=365))
    .add_extension(
        x509.BasicConstraints(ca=True, path_length=None),
        critical=True
    )
    .sign(ca_key, hashes.SHA256())
)

# Generate user key
user_key = rsa.generate_private_key(
    public_exponent=65537,
    key_size=2048
)

user_name = x509.Name([
    x509.NameAttribute(NameOID.COMMON_NAME, "Alice")
])

# CA issues user certificate
user_cert = (
    x509.CertificateBuilder()
    .subject_name(user_name)
    .issuer_name(ca_cert.subject)
    .public_key(user_key.public_key())
    .serial_number(x509.random_serial_number())
    .not_valid_before(datetime.now(timezone.utc))
    .not_valid_after(datetime.now(timezone.utc) + timedelta(days=365))
    .sign(ca_key, hashes.SHA256())
)

print("CA Certificate Created")
print("User Certificate Created")
print("Certificate Issued by CA")

# Verify user certificate signature
ca_key.public_key().verify(
    user_cert.signature,
    user_cert.tbs_certificate_bytes,
    __import__("cryptography").hazmat.primitives.asymmetric.padding.PKCS1v15(),
    user_cert.signature_hash_algorithm
)

print("Certificate Signature Verified Successfully!")
print("PKI Demonstration Completed")

'''
OUTPUT:
CA Certificate Created
User Certificate Created
Certificate Issued by CA
Certificate Signature Verified Successfully!
PKI Demonstration Completed
'''
