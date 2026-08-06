import time
while True:
    choice = input("1 See time\n2 Stop watch\n3 Exit\nWhat do you want\n")
    if choice == "1":
        while True:
            print(time.strftime("\r%I:%M:%S %P"),end = "")
            time.sleep(1)
    elif choice == "2":
        user_choice = input("What do you want\n1 reverse timer\n2 default timer\n")
        if user_choice == "1":
            while True:
                try:
                    start_value = int(input("Enter your start value\n"))
                    break
                except ValueError:
                    print("Please enter only number")
            if start_value <= 0:
                print("please enter value greater then 0")
            else:
                print("Timer")
                while (start_value > 0):
                    print(f"\r{start_value}",end = "")
                    time.sleep(1)
                    start_value -= 1
        elif user_choice == "2":
            while True:
                try:
                    stop_value = int(input("Enter your stop value\n"))
                    break
                except ValueError:
                    print("Please enter only number")
            if stop_value  <= 0:
                print("Please enter value greater then 0")
            else:
                print("Timer")
                i = 0
                while (i < stop_value):
                    print(f"\r{i}",end = "")
                    time.sleep(1)
                    i += 1
    elif choice == "3":
        print("You exit this")
        break
    else:
        print("Invalid input")
    print()