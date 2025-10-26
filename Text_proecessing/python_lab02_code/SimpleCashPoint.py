
def cashpoint(truepin, balance):
    pin = input("Enter your PIN: ")

    if pin != truepin:
        print("Wrong PIN")
        return

    print("Welcome! What would you like to do?")
    print("1. Check balance")
    print("2. Withdraw money")
    print("3. Mobile top-up")

    choice = input("Enter your choice (1/2/3): ")

    if choice == "1":
        print(f"Your balance is: £{balance:.2f}")

    elif choice == "2":
        amount = float(input("Enter withdrawal amount: £"))
        if amount > balance:
            print("Insufficient balance.")
        else:
            balance -= amount
            print(f"Withdrawal successful! Your new balance is: £{balance:.2f}")

    elif choice == "3":
        print("Service unavailable at the moment.")

    else:
        print("Invalid option selected.")

    print("<CASHPOINT SESSION ENDED>")


