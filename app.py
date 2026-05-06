from cryptography.fernet import Fernet

# Generate key (run once)
key = Fernet.generate_key()

cipher = Fernet(key)

note = input("Write your secret note: ")

encrypted_note = cipher.encrypt(note.encode())

print("\nEncrypted note:")
print(encrypted_note)

decrypted_note = cipher.decrypt(encrypted_note).decode()

print("\nDecrypted note:")
print(decrypted_note)
