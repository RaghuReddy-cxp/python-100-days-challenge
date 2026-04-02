#Simple file encryption(biginner)
#caesar cipher(shift-based)
# shift each character by a key
def encrypt_file(input_file, output_file, key):
    try:
        with open(input_file, "r") as f:
            data = f.read()
        encrypt= ""
        for char in data:
            encrypt += chr(ord(char) + key)

        with open(output_file, "w") as f:
            f.write(encrypt)
        print("File encrypted successfully")
    except FileNotFoundError:
        print("File not found.")

#decrypt file
def decrypt_file(input_file, output_file, key):
    try:
        with open(input_file, "r") as f:
            data = f.read()
        decrypt= ""
        for ch in data:
            decrypt += chr(ord(ch) - key)
        with open(output_file, "w") as f:
            f.write(decrypt)
        print("File decrypted successfully")
    except FileNotFoundError:
        print("File not found.")

