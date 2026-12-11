"""QuickCart Microservices - 
Authentication Service (QM-5)."""
import hashlib
import os
import re
_users = {}  # in-memory store for 
demo; real service uses PostgreSQL
EMAIL_RE
re.compile(r"^[^@\s]+@[^@\s]+\.
[^@\s]+$")
def hash_password(password: str, salt: 
bytes = None) -> str:
 """Return 'salt$hash' using PBKDF2-
HMAC-SHA256 (100,000 iterations)."""
salt = salt or os.urandom(16)
   digest =
hashlib.pbkdf2_hmac("sha256", 
password.encode(), salt, 100_000)
   return salt.hex() + "$" + digest.hex()


def verify_password(password: str, 
stored: str) -> bool:
  salt_hex, _ = stored.split("$")
    return hash_password(password, 
bytes.fromhex(salt_hex)) == stored



def register_user(email: str, password: 
str) -> dict:
if not EMAIL_RE.match(email):
 raise ValueError("Invalid email 
address")
if len(password) < 8:
 raise ValueError("Password must 
be at least 8 characters")
   if email in _users:
raise ValueError("Email already 
registered")
  _users[email] = {"password": 
hash_password(password), "verified":
False}
return {"email": email, "status": 
"PENDING_VERIFICATION"}
