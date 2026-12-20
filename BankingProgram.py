def showbalance() :
   print(f"Your balance is rs{balance:.2f}")


def deposit() :
    amount = float(input("Enter the amount you want to deposit :"))

    if amount <= 0 :
       print("Enter a valid amount to deposit :")
       return 0
    else :
       return amount

def withdraw() :
    amount = float(input("Enter the amount to withdraw :"))

    if amount <= 0 :
        print("Enter a valid amount to withdraw.")
        return 0
    elif amount > balance :
        print("Insufficient Balance")
        return  0
    else :
        return amount

balance = 0

while (1) :
    print("--BANKING SYSTEM--")
    print("1.Balance")
    print("2.Deposit")
    print("3.Withdraw")
    print("4.Exit")

    choice  = (input("Enter your choice (1-4) :"))


    if choice == '1' :
      showbalance()
    elif choice == '2' :
       balance  += deposit()
    elif choice == '3' :
       balance -= withdraw()
    elif choice == '4' :
       print("Thank you! Have a nice day!!")
    else :
       print("Select a valid choice!!!")


