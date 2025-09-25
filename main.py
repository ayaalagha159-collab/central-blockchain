import hashlib
import datetime

# هيكل البلوك المركزي
class Block:
    def __init__(self, index, timestamp, data, previous_hash):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_string = f"{self.index}{self.timestamp}{self.data}{self.previous_hash}"
        return hashlib.sha256(block_string.encode()).hexdigest()

# سلسلة البلوكات تُدار مركزيًا داخل التطبيق
central_blockchain = []

def setBlock(data):
    index = len(central_blockchain)
    timestamp = datetime.datetime.now().isoformat()
    previous_hash = central_blockchain[-1].hash if central_blockchain else "0"
    new_block = Block(index, timestamp, data, previous_hash)
    central_blockchain.append(new_block)

def getBlock(index):
    if 0 <= index < len(central_blockchain):
        return central_blockchain[index]
    else:
        return None

def blockExplorer():
    for block in central_blockchain:
        print(f"Block #{block.index}")
        print(f"Timestamp: {block.timestamp}")
        print(f"Data: {block.data}")
        print(f"Hash: {block.hash}")
        print(f"Previous Hash: {block.previous_hash}")
        print("-" * 40)

def mineBlock(data):
    print("Mining block...")
    setBlock(data)
    print("Block mined successfully!")

# مثال استخدام
if __name__ == "__main__":
    mineBlock({"sender": "Aya", "receiver": "Copilot", "amount": 100})
    mineBlock({"sender": "Ali", "receiver": "Sara", "amount": 50})

    blockExplorer()

    block = getBlock(1)
    if block:
        print("\nFetched Block:")
        print(f"Data: {block.data}")
    else:
        print("Block not found.")
