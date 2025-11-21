# Simple Banking System

balance = 0.0

def show_menu():
    print("\n--- Simple Banking System ---")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

while True:
    show_menu()
    choice = input("Enter your choice (1-4): ")

    if choice == '1':
        print(f"Your current balance is: ${balance:.2f}")
    elif choice == '2':
        amount = float(input("Enter amount to deposit: $"))
        if amount > 0:
            balance += amount
            print(f"${amount:.2f} deposited successfully.")
        else:
            print("Invalid deposit amount.")
    elif choice == '3':
        amount = float(input("Enter amount to withdraw: $"))
        if 0 < amount <= balance:
            balance -= amount
            print(f"${amount:.2f} withdrawn successfully.")
        else:
            print("Invalid withdrawal amount or insufficient funds.")
    elif choice == '4':
        print("Thank you for using the banking system. Thank You!")
        break
    else:
        print("Invalid choice. Please select a valid option.")
