import hashlib
import os

INPUT_FILE = "input/passwords.txt"
OUTPUT_FILE = "output/hashed_passwords.txt"

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

with open(INPUT_FILE, "r") as infile, open(OUTPUT_FILE, "w") as outfile:
    for line in infile:
        password = line.strip()
        hashed = hash_password(password)
        outfile.write(f"{password} -> {hashed}\n")

print(f"Hashed passwords saved to {OUTPUT_FILE}")