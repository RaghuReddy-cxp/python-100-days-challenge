# password based file encryption
#encrypt file data
# using Xor   
def encrypt_file(password):
    try:
        with open("data.txt" ,"rb") as f:
            data = bytearray(f.read())
        for i in range(len(data)):
            data[i] ^= ord(password[i % len(password)])

        with open("encrypted.bin" , "wb") as f:
            f.write(data)
        print("File Encrypted!")
    except FileNotFoundError:
        print("File not found")

#file decryption
def decrypt_file(password):
    try:
        with open("encrypted.bin" , "rb") as f:
            data = bytearray(f.read())
        for i in range(len(data)):
            data[i] ^= ord(password[i % len(password)])
        with open("decrypted.txt" , "wb") as f:
            f.write(data)
        print("File Decrypted!")
    except FileNotFoundError:
        print("File not found")

