import finance

def main():
    print("=== Personal Finance Tracker ===")

    while True:
        print("\n1. Add Income")
        print("2. Add Expense")
        print("3. View Balance")
        print("4. View Transactions")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            try:
                amount = float(input("Enter income amount: "))
                desc = input("Enter income description: ")
                finance.add_income(amount, desc)
            except ValueError:
                print("Invalid amount! Please enter a number.")

        elif choice == "2":
            try:
                amount = float(input("Enter expense amount: "))
                desc = input("Enter expense description: ")
                finance.add_expense(amount, desc)
            except ValueError:
                print("Invalid amount! Please enter a number.")

        elif choice == "3":
            balance = finance.get_balance()
            print(f"\n💰 Current Balance: ${balance:.2f}")

        elif choice == "4":
            finance.show_transactions()

        elif choice == "5":
            print("Goodbye! Your data has been saved.")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
