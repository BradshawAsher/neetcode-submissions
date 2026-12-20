class Node:
    def __init__(self, key, val):
        self.key, self.val = key, val
        self.prev = self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        #hash map + doubly linked list
        self.cap = capacity
        self.cache = {} # map key -> Node

        #left = LRU, right = MRU
        self.left, self.right = Node(0, 0), Node(0, 0)
        self.left.next, self.right.prev = self.right, self.left

    #helper: remove node from list
    def remove(self, node):
        prev, nxt = node.prev, node.next
        prev.next, nxt.prev = nxt, prev

    #helper: insert node at right (MRU position)
    def insert(self, node):
        prev, nxt = self.right.prev, self.right
        prev.next = nxt.prev = node
        node.next, node.prev = nxt, prev

    def get(self, key: int) -> int:
        if key in self.cache:
            #Move accessed node to MRU (right)
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].val

        return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        
        self.cache[key] = Node(key, value) #update mapping
        self.insert(self.cache[key]) # move to mru

        if len(self.cache) > self.cap:
            #Evict LRU (node right after self.left)
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]



        
