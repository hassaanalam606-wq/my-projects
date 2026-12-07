with open("currency.txt","r") as file:
    lines = file.readlines()

def TakeInput(text):
    while True:
        try:
            amount = float(input(f"{text}:\n"))
            break
        except ValueError:
            print("Please enter only number")
    return amount

deconvert = {}
for line in lines:
    parse = line.split("\t")
    deconvert[parse[0]] = parse[2].rstrip("\n")

converting = input("""
1 Convert It Other Currencies
2 Convert It Pakistan Rupees
    """)
if(converting=="1"):
    amount = TakeInput("Enter your amount")
    [print(i) for i in deconvert.keys()]
    choice = input("Enter your choice:\n").title()
    print(f"Your {amount} is in {choice} is {amount/float(deconvert[choice])}")
elif(converting=="2"):
    [print(i) for i in deconvert.keys()]
    choice = input("Enter your choice:\n").title()
    amount = TakeInput("Enter your amount")
    print(f"Your {choice} is{amount} in Pakistan Rupees is {amount*float(deconvert[choice])}")