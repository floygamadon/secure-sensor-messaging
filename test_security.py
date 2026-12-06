import time
from security import encrypt_message, decrypt_message

message = {
    "type": "PUBLISH",
    "sensor_id": "sensor_1",
    "topic": "temperature",
    "sequence": 1,
    "value": 25.31,
    "timestamp": time.time()
}

print("Original message:")
print(message)

encrypted = encrypt_message(message)

print("\nEncrypted message:")
print(encrypted.decode("utf-8"))

decrypted = decrypt_message(encrypted)

print("\nDecrypted message:")
print(decrypted)

assert message == decrypted

print("\nSUCCESS: Encryption and decryption working!")

# Tampering test
import base64
from cryptography.exceptions import InvalidTag

print("\n--- Tampering Test ---")

raw_data = bytearray(base64.b64decode(encrypted))

# Modify one byte of the encrypted message
raw_data[-1] ^= 1

tampered = base64.b64encode(raw_data)

try:
    decrypt_message(tampered)

except InvalidTag:
    print("SUCCESS: Tampered message rejected!")

else:
    raise AssertionError("Tampered message was accepted")
