"""
Blockchain classes: Transaction, Block, and Blockchain.
"""

import hashlib
import json
from datetime import datetime


class Transaction:
    """Represents a transaction between two addresses."""
    
    def __init__(self, sender, receiver, amount):
        """Initialize transaction with sender, receiver, amount."""
        # Instance attributes for transaction details
        self.sender = sender
        self.receiver = receiver
        self.amount = amount
        self.timestamp = datetime.now()  # Records when transaction was created

    def __str__(self):
        """String representation of transaction - magic method."""
        return f"{self.sender} -> {self.receiver}: {self.amount} BTC"
    
    def to_dict(self):
        """Convert transaction to dictionary for hashing."""
        # Need a dictionary because JSON requires key-value pairs for hashing
        return {
            'sender': self.sender,
            'receiver': self.receiver,
            'amount': self.amount,
            'timestamp': str(self.timestamp)
        }


class Block:
    """Represents a block in the blockchain."""
    
    def __init__(self, index, transaction):
        """Initialize block with index and transaction."""
        # Instance attributes for block data
        self.index = index
        self.transaction = transaction
        self.timestamp = datetime.now()
        self.hash = self._compute_hash()  # Hash computed immediately
    
    def _compute_hash(self):
        """Compute SHA256 hash of the block - private method."""
        # Create a dictionary to organise all block data
        block_data = {
            'index': self.index,
            'transaction': self.transaction.to_dict(),
            'timestamp': str(self.timestamp)
        }
        # Converts to a JSON string, sort_keys ensures same order every time
        # Extremely necessary as same data must produce same hash
        block_string = json.dumps(block_data, sort_keys=True)
        
        # SHA256 creates unique fingerprint: if data changes, hash changes
        return hashlib.sha256(block_string.encode()).hexdigest()
    
    def __str__(self):
        """String representation of block: magic method."""
        return f"Block {self.index}: {self.transaction}"


class GenesisBlock(Block):
    """The first block in the blockchain"""

    def __init__(self):
        """Initialize genesis block with dummy transaction."""
        # Genesis block needs a transaction, so made a dummy one
        dummy_tx = Transaction("Genesis", "Genesis", 0)
        
        # super() calls the parent Block class constructor
        super().__init__(index=0, transaction=dummy_tx)


class Blockchain:
    """Manages the blockchain - demonstrates composition (has Blocks)."""
    
    def __init__(self):
        """Initialize blockchain with genesis block."""
        # Chain starts with genesis block, every blockchain needs a first block
        self.chain = [GenesisBlock()]
    
    def add_block(self, transaction):
        """Add a new block with the transaction."""
        # New block's index is current chain length - that is why len is used
        index = len(self.chain)
        
        # Create new block
        new_block = Block(index, transaction)
        
        # Add to chain using list method
        self.chain.append(new_block)
        print(f"Block {index} added to the chain!")
    
    def view_chain(self):
        """Display all blocks in the chain."""
        # Check if chain is empty
        if not self.chain:
            print("Blockchain is empty!")
            return
        
        print(f"\nBlockchain ({len(self.chain)} blocks):")
        
        # For loop iterates through each block in the chain
        for block in self.chain:
            print(f"  {block}")
            # Shows first 16 characters of hash for readability
            print(f"    Hash: {block.hash[:16]}...")
    
    def is_valid(self):
        """Check if blockchain is valid."""
        # For loop through chain, validates each block
        for block in self.chain:
            # Check each block's hash
            if block.hash != block._compute_hash():
                return False
        
        return True