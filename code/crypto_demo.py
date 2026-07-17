import hashlib
import hmac


message = b"example message"
digest = hashlib.sha256(message).hexdigest()
tag = hmac.new(b"shared secret", message, hashlib.sha256).hexdigest()
print("SHA-256:", digest)
print("HMAC hex length:", len(tag))
print("HMAC verifies:", hmac.compare_digest(
    tag, hmac.new(b"shared secret", message, hashlib.sha256).hexdigest()
))
