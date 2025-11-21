import hashlib
import requests

def check_password_pwned(password):
    # Hash the password using SHA-1 (required by HIBP API)
    sha1_password = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
    
    # First 5 characters of the SHA1 hash (prefix)
    prefix = sha1_password[:5]
    suffix = sha1_password[5:]
    
    # Query the HIBP API using k-Anonymity model
    url = f"https://api.pwnedpasswords.com/range/{prefix}"
    response = requests.get(url)
    
    if response.status_code != 200:
        raise RuntimeError(f"Error fetching from API: {response.status_code}")
    
    # Check if the hash suffix is in the response
    hashes = (line.split(':') for line in response.text.splitlines())
    for h, count in hashes:
        if h == suffix:
            return int(count)
    return 0

def check_file(filename):
    with open(filename, 'r') as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            username, password = line.split(',')
            count = check_password_pwned(password)
            if count:
                print(f"[!] {username}'s password was found {count} times in data breaches!")
            else:
                print(f"[+] {username}'s password is safe (not found in leaks).")

if __name__ == "__main__":
    filename = input("Enter the filename containing usernames and passwords: ")
    check_file(filename)
