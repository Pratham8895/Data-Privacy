import hashlib

def hash_password(password):
    sha_signature = hashlib.sha256(password.encode()).hexdigest()
    return sha_signature

if __name__ == "__main__":
    password = input("Enter your password: ")
    hashed = hash_password(password)
    print("SHA-256 Hashed Password:", hashed)
