"""
Mini Banking System

A simple banking system that allows:
- Account creation
- Deposits
- Withdrawals
- Transaction tracking
- Account summary display
"""



# Simulated Database


accounts = []



# Helper Function: Find Account


def find_account(name: str):
    """
    Find an account by name.
    """
    for account in accounts:
        if account["name"].lower() == name.lower():
            return account
    return None



# Create Account


def create_account(name: str, initial_balance: float):
    """
    Create a new bank account.
    """
    if initial_balance < 0:
        raise ValueError("Initial balance cannot be negative.")

    if find_account(name):
        raise ValueError("Account with this name already exists.")

    account = {
        "name": name,
        "balance": initial_balance,
        "transactions": []
    }

    accounts.append(account)
    return account



# Deposit


def deposit(name: str, amount: float):
    """
    Deposit money into an account.

    """
    if amount <= 0:
        raise ValueError("Deposit amount must be greater than 0.")

    account = find_account(name)

    if not account:
        raise ValueError("Account not found.")

    account["balance"] += amount

    account["transactions"].append({
        "type": "Deposit",
        "amount": amount
    })

    return account["balance"]



# Withdraw


def withdraw(name: str, amount: float):
    """
    Withdraw money from an account
    """
    if amount <= 0:
        raise ValueError("Withdrawal amount must be greater than 0.")

    account = find_account(name)

    if not account:
        raise ValueError("Account not found.")

    if amount > account["balance"]:
        raise ValueError("Insufficient funds.")

    account["balance"] -= amount

    account["transactions"].append({
        "type": "Withdrawal",
        "amount": amount
    })

    return account["balance"]



# Show Account Summary


def show_account(name: str):
    """
    Display account summary including transactions.
    """
    account = find_account(name)

    if not account:
        print("Account not found.")
        return

    print(f"\nAccount Summary for {account['name']}")
    print(f"Current Balance: ${account['balance']}")

    print("Transactions:")
    if not account["transactions"]:
        print("No transactions yet.")
    else:
        for transaction in account["transactions"]:
            print(f"- {transaction['type']} : ${transaction['amount']}")



# Testing Section


def run_tests():
    """
    Execute example banking scenarios.
    """
    create_account("An", 1000)

    deposit("An", 200)
    deposit("An", 300)

    withdraw("An", 150)
    withdraw("An", 100)

    try:
        withdraw("An", 5000)  # Overdraft test
    except ValueError as error:
        print("Error:", error)

    try:
        create_account("An", 500)  # Duplicate account test
    except ValueError as error:
        print("Error:", error)

    show_account("An")


run_tests()
