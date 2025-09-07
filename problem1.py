import hashlib
import datetime

class Block:
    def __init__(self, data , previous_hash):
        self.data = data
        self.previous_hash = previous_hash
        self.timestamp = datetime.datetime.now()
        self.hash = self.calculate_hash()
    
    def calculate_hash(self):
        hash_string = str(self.data) + str(self.previous_hash) + str(self.timestamp)
        return hashlib.sha256(hash_string.encode()).hexdigest()
    
class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]
    
    def create_genesis_block(self):
        return Block("Genesis Block" , "0")
    
    def add_block(self, new_block):
        new_block.previous_hash = self.chain[-1].hash
        new_block.hash = new_block.calculate_hash()
        self.chain.append(new_block)
        print("Block added\n")
    
    def traverse(self):
        for i in range(0,len(self.chain)):
            print("Data: ", self.chain[i].data)
            print("Timestamp: " , self.chain[i].timestamp)
            print("Previous_hash: " , self.chain[i].previous_hash)
            print("Current block hash: " , self.chain[i].hash)
            print("-" * 50)
        



blockchain = Blockchain()

print("Adding Block1...")
blockchain.add_block(Block("Block 1", ""))

print("Adding Block2...\n")
blockchain.add_block(Block("Block 2", ""))

print("Adding Block3...\n")
blockchain.add_block(Block("Block 3", ""))

# print("Adding Block4...\n")
# blockchain.add_block(Block("Block 4", ""))

blockchain.traverse()
    
