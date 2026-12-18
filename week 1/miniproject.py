# Mini Project (W1):
# “Simple ATM Simulator”
# ● User login (PIN-based)
# ● Options: check balance, deposit, withdraw
# ● Use functions for each operation
correct_pin="1234"
balance=5000.0
def check_balance():
    print("your current balance is :",balance)

def deposit(amount):
    global balance
    if amount>0:
        balance+=amount
        print("amount desposited successfully. new balnce is :",balance)
    else:
        print("invalid deposit amount")

def withdraw(amount):
    global balance
    if amount>0 and amount<=balance:
        balance-=amount
        print("amount withdrawn successfully. new balance is :",balance)
    else:
        print("invalid withdraw amount or insufficient balance")

pin=int(input("enter your pin:"))

if pin==int(correct_pin):
    print("login successful")
    while True:
        print("/nATM Menu:")
        print("1. Check Balance")
        print("2. Deposit") 
        print("3. Withdraw")
        print("4. Exit")

        choice=int(input("enter your choice:"))
        if choice==1:
            check_balance()
        elif choice==2:
            amount=float(input("enter amount to deposit:"))
            deposit(amount)
        elif choice==3:
            amount=float(input("enter amount to withdraw:"))
            withdraw(amount)
        elif choice==4:
            print("thank you for using the ATM. Goodbye!")
            break
        else:
            print("invalid choice. please try again.")


else:
    print("invalid pin")


