from bank import BankAccount


class SavingsAccount(BankAccount):
    """Represents a savings account that earns interest."""

    def __init__(self, account_number, owner, balance=0, interest_rate=0.0):
        # Call the parent class initializer for shared attributes
        super().__init__(account_number, owner, balance)
        self.interest_rate = interest_rate

    def apply_interest(self):
        """Calculates interest based on the percentage rate and adds it to the balance."""
        interest = self.balance * (self.interest_rate / 100)
        self.balance += interest
        return self.balance

    def __str__(self):
        """Overrides the base __str__ to include the interest rate."""
        return f"{super().__str__()}, Interest Rate: {self.interest_rate}%"


if __name__ == "__main__":
    # 1. Create an instance of SavingsAccount (e.g., 5% interest rate)
    savings = SavingsAccount("109108107", "Sam", 1000, interest_rate=5)
    print("Initial:", savings)

    # 2. Demonstrate inherited deposit and withdraw methods
    savings.deposit(500)
    print("After $500 deposit:", savings)

    savings.withdraw(300)
    print("After $300 withdrawal:", savings)

    # 3. Apply interest and verify the updated balance and display
    savings.apply_interest()
    print("After applying interest:", savings)

# Output:
# Initial: Account 109108107 – Owner: Sam, Balance: $1000, Interest Rate: 5%
# After $500 deposit: Account 109108107 – Owner: Sam, Balance: $1500, Interest Rate: 5%
# After $300 withdrawal: Account 109108107 – Owner: Sam, Balance: $1200, Interest Rate: 5%
# After applying interest: Account 109108107 – Owner: Sam, Balance: $1260.0, Interest Rate: 5%