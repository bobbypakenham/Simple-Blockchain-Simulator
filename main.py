"""
Main entry point for the simple blockchain simulator.
"""

# Import classes from other modules
from wallet import Wallet
from blockchain import Transaction, Blockchain


def main():
    """Main function with interactive menu."""
    # Initialises blockchain and wallet dictionary
    blockchain = Blockchain()
    wallets = {}  # Dictionary to store wallets by address
    
    print("=" * 40)
    print("Simple Blockchain Simulator")
    print("=" * 40)
    
    # While loop: menu runs until user exits
    while True:
        print("\nMenu:")
        print("1. Create wallet")
        print("2. View wallet")
        print("3. Send transaction")
        print("4. View blockchain")
        print("5. Validate blockchain")
        print("6. Show wallet & chain stats")
        print("7. Exit")
        
        choice = input("\nChoice (1-7): ")
        
        # Option 1: Create wallet
        if choice == "1":
            address = input("Wallet name: ")

            # Check if wallet already exists in dictionary
            if address in wallets:
                print("Wallet already exists!")

                # Create new wallet instance
            else:
                wallets[address] = Wallet(address)
                print("Wallet created with 100 BTC!")
        
        # Option 2: View wallet
        elif choice == "2":
            address = input("Wallet name: ")
            if address in wallets:
                # Print wallet using __str__ magic method
                print(wallets[address])
            else:
                print("Wallet not found!")
        
        # Option 3: Send transaction
        elif choice == "3":
            sender = input("From: ")
            receiver = input("To: ")
            
            # Validate both wallets exist
            if sender not in wallets or receiver not in wallets:
                print("Both wallets must exist!")
                continue
            
            # Try/except: error handling for invalid input
            try:
                amount = float(input("Amount: "))
            except ValueError:
                print("Invalid amount!")
                continue
            
            # Process transaction if sender has sufficient balance
            if wallets[sender].send(amount):
                wallets[receiver].receive(amount)

                # Create transaction and add to blockchain
                tx = Transaction(sender, receiver, amount)
                blockchain.add_block(tx)
        
        # Option 4: View blockchain
        elif choice == "4":
            blockchain.view_chain()
        
        # Option 5: Validate blockchain
        elif choice == "5":
            if blockchain.is_valid():
                print("Blockchain is VALID!")
            else:
                print("Blockchain is INVALID!")

        # Option 6: Show statistics        
        elif choice == "6":
            print("\n---Blockchain Info---")

            # Access class attribute
            print(f"Total wallets created: {Wallet.total_wallets}")
            print(f"Total blocks in chain: {len(blockchain.chain)}")

        # Option 7: Exit    
        elif choice == "7":
            print("Goodbye!")
            break
        
        # Invalid choice
        else:
            print("Invalid choice!")


# Standard Python pattern - only run if executed directly
if __name__ == "__main__":
    main()
