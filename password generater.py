from random import choice
while True:
    try:
        length = int(input("Enter length which you required passward\n"))
        break
    except ValueError:
        print("Please enter only number")
charactors = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz123456789"
print("Your Password")
for i in range(length):
    print(f"{choice(charactors)}",end = "")
print()