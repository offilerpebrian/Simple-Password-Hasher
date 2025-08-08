# Simple Password Hasher

This is a mini project for hashing a list of passwords using SHA-256. Useful for demonstrating how plaintext passwords can be secured.

## Features
- Reads passwords from a file
- Hashes each password with SHA-256
- Saves output to a file

## Usage
```bash
python hash_passwords.py
```

## Folder Structure
```
simple-password-hasher/
├── hash_passwords.py
├── input/
│   └── passwords.txt
├── output/
│   └── hashed_passwords.txt (generated)
```

## Example Output
```
admin123 -> e99a18c428cb38d5f260853678922e03abd8334...
password -> 5e884898da28047151d0e56f8dc6292773603d...
...
```

> ⚠️ For educational use only. Do not use for actual password storage in production without salt.