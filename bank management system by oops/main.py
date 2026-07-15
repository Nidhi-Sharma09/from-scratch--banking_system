from customer import Customer
from account import BankAccount

name= input("Enter your full name:   ").lower()
account_number= int(input("Enter your account number:   \n"))

customer= Customer(name, account_number)
account= BankAccount(account_number,500)

while True:
    print("\n1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")


    choice = input("Enter choice: ")

    if choice == "1":
        amount = int(input("Enter amount: "))
        account.deposit(amount)

    elif choice == "2":
        amount = int(input("Enter amount: "))
        account.withdraw(amount)

    elif choice == "3":
        account.check_balance()

    elif choice == "4":
        print("Thank you for using our bank!")
        break

    else:
        print("Invalid choice.")

