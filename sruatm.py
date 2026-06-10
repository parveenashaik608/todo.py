databasePin=1234
pin=int(input("hey hi! please enter your pin: "))
if pin==databasePin:
    balance=10000
    print("###ATM MENU###")
    print("1. Check Balance")
    print("2. Deposit Amount")
    print("3. Withdraw Amount")
    print("4. Exit")
    choice=int(input("Enter your choice: "))
    if choice==1:
        print("Your balance is:", balance)
    elif choice==2:
        amount=int(input("Enter the amount that you want to deposit: "))
        balance=balance+amount
        print("your deposit is seccessful..")
    elif choice==3:
        amount=int(input("Enter the amount that you want to withdraw: "))
        if amount>balance:
            print("you have insufficient balance..")
        else:
            balance=balance-amount
            print("your withdraw is seccessful..")
    elif choice==4:
        print("transaction is completed..")
    else:
        print("you have selected invalid option please check it again...thank you..")
else:
    print("you have entered wrong pin please check it again...thank you..")