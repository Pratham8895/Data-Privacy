import random

def generate_password(dictionary_file, num_words=4):
    try:
        with open(dictionary_file, 'r') as file:
            words = [w.strip() for w in file if w.strip().isalpha()]
    except FileNotFoundError:
        print("Error: Dictionary file not found.")
        return None

    if len(words) < num_words:
        print("Error: Dictionary does not have enough words.")
        return None

    chosen = random.sample(words, num_words)
    
    password = '-'.join(chosen)
    
    return password

if __name__ == "__main__":
    dictionary = input("Enter dictionary file name (e.g., words.txt): ")
    num = int(input("Enter number of words for password: "))

    password = generate_password(dictionary, num)
    if password:
        print("\nGenerated Password:", password)
