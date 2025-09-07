import hashlib

class MerkleTree:
    def __init__(self, row_data: list[str]):
        self.row_data = row_data
        self.size_of_transaction = len(row_data)
        self.merkleTree = [""] * (2 * self.size_of_transaction)

    def buildMerkleTree(self):
        # print(f"size of transaction: {self.size_of_transaction}")
        for i in range(self.size_of_transaction):
            # print(f"i -> {i}\n")
            self.merkleTree[self.size_of_transaction + i] = hashlib.sha256(self.row_data[i].encode()).hexdigest()

        for i in range(self.size_of_transaction - 1, 0, -1):
            # print(f"I -{i} \n")
            left_child = self.merkleTree[2 * i]
            right_child = self.merkleTree[2 * i + 1]
            self.merkleTree[i] = hashlib.sha256((left_child + right_child).encode()).hexdigest()

        print("\nMerkle Tree Array:")
        for i, node in enumerate(self.merkleTree):
            print(f"Index {i}: {node}")

    def checkMembership(self, target_index: int, content: str) -> bool:
        target_hash = hashlib.sha256(content.encode()).hexdigest()
        node_index = self.size_of_transaction + target_index

        while node_index > 1:
            parent_index = node_index // 2
            # print("Parent index: " , parent_index)
            sibling_index = node_index + 1 if node_index % 2 == 0 else node_index - 1
            sibling_hash = self.merkleTree[sibling_index]

            if node_index % 2 == 0:
                target_hash = hashlib.sha256((target_hash + sibling_hash).encode()).hexdigest()
            else:
                target_hash = hashlib.sha256((sibling_hash + target_hash).encode()).hexdigest()

            node_index = parent_index

        return target_hash == self.merkleTree[1]

    def get_merkle_root(self) -> str:
        return self.merkleTree[1]


transactions = ["Transaction 1", "Transaction 2", "Transaction 3", "Transaction 4"] #"Transaction 5"
merkle = MerkleTree(transactions)

merkle.buildMerkleTree()

print("\nCheck Membership Results:")
print(merkle.checkMembership(2, "Transaction 3"))  
print(merkle.checkMembership(1, "Transaction 2")) 
print(merkle.checkMembership(3, "Transaction 5")) 
print(merkle.checkMembership(2, "Transaction 3"))

print("\nMerkle Root:", merkle.get_merkle_root() + "\n")
