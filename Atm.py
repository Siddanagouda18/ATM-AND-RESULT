balance = 2000
while True:
    print("\n -: ATM MENU :-")
    print("1.Check Balance: ")
    print("2.Deposit: ")
    print("3.Withdraw: ")
    print("4.Exit: ")

    choice=int(input("Enter your Choice: "))
    if choice==1:
        print(f"The Account balance is {balance}")

    elif choice==2:
        deposit=int(input("Enter the amount you want to deposit: "))
        balance=balance+deposit
        print("Amount Deposited Successfully")
    elif choice ==3:
        withdraw=int(input("Enter the Amount You want to withdraw: "))
        if balance >= withdraw:
            print("The Amount Withdrawn Successfully")
            balance = balance-withdraw
        else:
            print("Insufficient Balance")
            
    elif choice==4:
        print("\n       Thank you for Using Atm       ")
        break

    else:
        print("Invalid Choice")