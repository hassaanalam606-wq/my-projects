text = input("Enter text convert in binary\n").capitalize()
print("Your text in binary")
for digit in text:
    num = ord(digit)
    binary = bin(num)[3:].zfill(8)
    print(binary,end = ",")