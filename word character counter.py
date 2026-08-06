text = input("Enter text for counting\n")
choice = input("1 Word Count\n2 Character Count\nWhat do you want\n")
if choice == "1":
    print(f"Your text has {len(text.split())} words")
elif choice == "2":
    take = input("1 Count Without Space\n2 Count Include Space\nWhat do you want\n")
    if take == "1":
        print(f"Your text has {len(text.replace(" ",""))} characters in with out space")
    elif take == "2":
        print(f"Your text has {len(text)} characters include space")
    else:
        print("Invelid Choice")
else:
    print("Invalid Choice")