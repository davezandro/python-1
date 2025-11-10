
                                                # ASSIGNMENT
while True:
    print("\nSimple Banking Sysytem")
    print("1. check Balance")
    print("2. Deposit money")
    print("3. Withdraw money")
    print("4. Exit")

    # choice of user
    choice = input("Enter Your choice(1-4):")

    # check balance
    if choice == "1":
        print(f"Your balance is: #{balance:.2f}")

    elif choice == "2":
        amount = float(input("Enter amount to deposit: #"))
        balance += amount 
        print(f"deposit successful. New Balance: #{balance:.2f}")

        # withdraw
    elif choice == "3":
        amount = float(input("ENter amount to withdraw: #"))
        if amount > balance:
            print("insufficient funds!!")
        else:
            balance -= amount
            print(f" withdrawal successful. new balance: #{balance:.2f}")

            # Exit
    elif choice == "4":
        print("thank you for using our banking system!!")
        break

        # invalid choice
    else:
        print("INVALID CHOICE. PLEASE TRY AGAIN")


   