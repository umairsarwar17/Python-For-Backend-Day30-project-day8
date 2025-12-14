accounts = {}

def create_account():
    name = input("Enter name: ")
    accounts[name] = 0

def deposit():
    name = input("Account name: ")
    amount = int(input("Amount: "))
    accounts[name] += amount

def withdraw():
    name = input("Account name: ")
    amount = int(input("Amount: "))
    if accounts[name] >= amount:
        accounts[name] -= amount
    else:
        print("Insufficient balance")

def check_balance():
    name = input("Account name: ")
    print("Balance:", accounts.get(name, "Account not found"))

while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Balance 5.Exit")
    choice = input("Choose: ")

    if choice == "1":
        create_account()
    elif choice == "2":
        deposit()
    elif choice == "3":
        withdraw()
    elif choice == "4":
        check_balance()
    elif choice == "5":
        break
