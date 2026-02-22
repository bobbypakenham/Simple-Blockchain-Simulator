"""
Wallet class for managing user accounts.
"""


class Wallet:
    """Represents a user's wallet with an address and balance."""

    total_wallets = 0  # Class attribute - shared by all wallets
    
    def __init__(self, address):
        """Initialize wallet with address and starting balance of 100 BTC."""
        # Instance attributes - unique to each wallet
        self.address = address
        self.balance = 100
        # Increment class attribute to track total wallets created
        Wallet.total_wallets += 1
    
    def send(self, amount):
        """Send money from this wallet."""
        # Check if wallet has sufficient balance before sending
        if amount > self.balance:
            print(f"Not enough balance! You have {self.balance} BTC")
            return False
        # Deduct amount from balance
        self.balance -= amount
        return True
    
    def receive(self, amount):
        """Receive money to this wallet."""
        # Add amount to balance
        self.balance += amount
    
    def __str__(self):
        """String representation of wallet - magic method."""
        return f"{self.address}: {self.balance} BTC"