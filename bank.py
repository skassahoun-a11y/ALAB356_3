class BankAccount:
    """Represents a basic bank account."""

    def __init__(self, account_number, owner, balance=0):
        self.account_number = account_number
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        """Adds a positive amount to the account balance."""
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        """Subtracts amount from balance if sufficient funds exist."""
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.balance:
            raise ValueError("Insufficient funds for this withdrawal.")
        self.balance -= amount
        return self.balance

    def __str__(self):
        """Returns a formatted string representation of the account."""
        return f"Account {self.account_number} – Owner: {self.owner}, Balance: ${self.balance}"


if __name__ == "__main__":
    # 1. Create an instance of BankAccount
    account = BankAccount("1020304", "Samson", 500)
    print("Initial:", account)

    # 2. Demonstrate a successful deposit
    account.deposit(200)
    print("After $200 deposit:", account)

    # 3. Demonstrate a successful withdrawal
    new_bal = account.withdraw(150)
    print(f"After $150 withdrawal (returned ${new_bal}):", account)

    # 4. Attempt a withdrawal that exceeds the balance
    try:
        print("Attempting to withdraw $1000...")
        account.withdraw(1000)
    except ValueError as e:
        print(f"Transaction failed: {e}")
# Output:
# Initial: Account 1020304 – Owner: Samson, Balance: $500
# After $200 deposit: Account 1020304 – Owner: Samson, Balance: $700
# After $150 withdrawal (returned $550): Account 1020304 – Owner: Samson, Balance: $550
# Attempting to withdraw $1000...
# Transaction failed: Insufficient funds for this withdrawal.