class Contact:
    def __init__(self, name: str, number: str):
        self.name = name
        self.number = number

    def __str__(self):
        return f"{self.name}: {self.number}"
    

class Node:
    def __init__(self, key: str, value):
        self.key = key
        self.value = value
        self.next = None

    def __str__(self):
        return f"{self.value}"

class HashTable:
    def __init__(self, size: int):
        self.size = size
        self.data = [None] * size
    
    def hash_function(self, key: str) -> int:
        total = 0
        for char in key:
            total += ord(char)
        return total % self.size
    
    def insert(self, key: str, number: str):
        index = self.hash_function(key)
        new_contact = Contact(key, number)
        new_node = Node(key, new_contact)

        if self.data[index] is None:
            self.data[index] = new_node
            return
        
        current = self.data[index]
        while current:
            if current.key == key:
                current.value.number = number
                return
            if current.next is None:
                current.next = new_node
                return
            current = current.next

    def search(self, key: str):
        index = self.hash_function(key)
        current = self.data[index]
        while current:
            if current.key ==key:
                return current.value
            current = current.next
        return None
    
    def print_table(self) -> None:
        for i in range(self.size):
            print(f"Index {i}:", end = " ")
            if self.data[i] is None:
                print("Empty")
            else:
                current = self.data[i]
                while current:
                    print(f" - {current.value}", end = " -> " if current.next else "")
                    current = current.next
                print()


# Test your hash table implementation here.  
table = HashTable(10)

print("Initial table:")
table.print_table()
print("\n --- Inserting contacts ---")

table.insert("Alice", "123-456-7890")
table.insert("Bob", "987-654-3210")
table.insert("Charlie", "555-555-5555")
table.insert("Amy", "222-333-4444")  # Potential collision with Bob
table.insert("Alice", "111-222-3333")  # Update Alice's number

print("Table after insertions:")
table.print_table()

print("\n --- Searching for Bob in contacts ---")
contact = table.search("Bob")
print("Result:", contact)

print("\n --- Searching for Eve in contacts ---")
contact = table.search("Eve")
print("Result:", contact) # should be None

print("\nTesting potential collision entries (Amy and Bob):")
table.print_table()


# Why is a hash table the right structure for fast lookups?
# A hash table provides near constant time (0(1)) lookup for keys because it uses hash function
# to directly compute the index where the data is stored. Unlike a list, that might require scanning
# every element, or a tree, that requires traversing nodes (O(log n)) for balanced trees, a hash table lets you go 
# straight to the location of the item.

# How did you handle collisions?
# In this code I used serperate chaing, which means each index hold a linked list of nodes. When a collision happens,
# the new node is appended to the list. When searching or updating, we traverse the linked list at that index to find the right node.

# When might an engineer choose a hash table over a list or tree?
# A hash table might be used when the engineer needs fast insertion, deletion, or search by key, when ordering is not important. 
# for example when making a login system where they need to store unsernames and the corresponding account information a hash table is more
# likely to be used than a list or tree because you are searching for a specific username. 