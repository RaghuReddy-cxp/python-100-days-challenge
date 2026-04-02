#caesar cipher
#a substitution cipher where each  letter in a message is shifted by a fixed number of positions
#features
'''
Encrypt a message
decrypt a message
works for uppercase and lower case
ignore number and symbols
'''

#encrypt data
def encrypt(message, shift):
    result = ""
    for char in message:
        if char.isupper():
            result +=  chr((ord(char) - 65 + shift) % 26 + 65)
        elif char.islower():
            result += chr((ord(char) - 97 + shift) % 26 + 97)
        else:
            result += char
    return result
#decrypt data
def decrypt(text, shift):
    return encrypt(text, -shift)  #negative shift number

while True:
    try:
        print("-------caesar cipher ----------")
        print("1.encrypt data")
        print("2.decrypt data")
        print("3.exit")

        choice = int(input("Enter your choice:"))

        if choice == 1:
            text = input("Enter message:")
            shift = int(input("Enter shift:"))  #shift number to shift the data
            print("Encrypted text :", encrypt(text, shift))
        elif choice == 2:
            text = input("Enter message:")
            shift = int(input("Enter shift:"))
            print("Decrypted text:", decrypt(text, shift))
        elif choice == 3:
            print("Exiting...")
            exit(0)
        else:
            print("Invalid choice")

    except ValueError:
        print("Invalid choice")

