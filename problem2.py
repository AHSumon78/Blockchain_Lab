import hashlib
import datetime

class Block:
    def __init__(self, data, previous_hash):
        self.data = data
        self.previous_hash = previous_hash
        self.nonce = 0
        self.timestamp = datetime.datetime.now()
        self.hash = self.calculate_hash()
    
    def calculate_hash(self):
        hash_string = str(self.data) + str(self.previous_hash) + str(self.nonce) + str(self.timestamp)
        return hashlib.sha256(hash_string.encode()).hexdigest()
    
    def mine_block(self, difficulty):
        while self.hash[:difficulty] != "0" * difficulty:
            self.nonce += 1
            self.hash = self.calculate_hash()
        print("Block Mined : {}".format(self.hash) + "\n")

class Blockchain:
    def __init__(self):
        self.difficulty = 2
        self.chain = [self.create_genesis_block()]
    
    def create_genesis_block(self):
        return Block("Genesis Block" , "0")
    
    def add_block(self, new_block):
        new_block.previous_hash = self.chain[-1].hash
        new_block.mine_block(self.difficulty)
        self.chain.append(new_block)

    def traverse(self):
        for i in range(0,len(self.chain)):
            print("Data: ", self.chain[i].data)
            print("Timestamp: " , self.chain[i].timestamp)
            print("Previous_hash: " , self.chain[i].previous_hash)
            print("Current block hash: " , self.chain[i].hash)
            print("-" * 50)

    def is_chain_valid(self):
        for i in range(0, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i-1]

            if current_block.hash != current_block.calculate_hash():
                return False
            
            if current_block.previous_hash != previous_block.hash:
                return False  
        
        return True

blockchain = Blockchain()

print("Mining Block 1...")
blockchain.add_block(Block("Block 1" , ""))

print("Mining Block 2...")
blockchain.add_block(Block("Block 2" , ""))

print("Mining Block 3...")
blockchain.add_block(Block("Block 3" , ""))

print("Mining Block 4...")
blockchain.add_block(Block("Block 4" , ""))

blockchain.traverse()

print("\nIs the chain valid?")

blockchain.chain[1].data = "RUCSE"

if blockchain.is_chain_valid() == True:
    print("It is a valid blockchain. No tempered block has been detected yet\n")

if blockchain.is_chain_valid() != True:
    print("It is not a valid blockchain. One or many block has been tempered.\n")
