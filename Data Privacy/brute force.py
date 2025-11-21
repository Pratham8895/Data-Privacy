import itertools
import string
import time

def brute_force_attack(target_password, max_length=4):
    characters = string.ascii_lowercase + string.digits 
    start_time = time.time()
    attempts = 0

    for length in range(1, max_length + 1):
        for guess in itertools.product(characters, repeat=length):
            attempts += 1
            guess = ''.join(guess)
            if guess == target_password:
                end_time = time.time()
                print(f"[+] Password found: '{guess}'")
                print(f"Attempts: {attempts}")
                print(f"Time taken: {end_time - start_time:.4f} seconds")
                return
    print("[-] Password not found within given length limit.")

if __name__ == "__main__":
    password = input("Enter a password to simulate brute-force (e.g., 'abc' or 'a1b2'): ")
    max_len = int(input("Enter maximum length to try: "))
    brute_force_attack(password, max_len)
