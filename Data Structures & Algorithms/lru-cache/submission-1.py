class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class DLL:
    def __init__(self):
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head

    def insert(self, key, val):
        node = Node(key, val)
        prevNode = self.tail.prev
        prevNode.next = node
        node.prev = prevNode
        node.next = self.tail
        self.tail.prev = node
        return node

    def remove(self, node):
        prevNode = node.prev
        nextNode = node.next
        prevNode.next = nextNode
        nextNode.prev = prevNode

    def removeHead(self):
        node = self.head.next
        nextNode = node.next
        self.head.next = nextNode
        nextNode.prev = self.head
        return node

class LRUCache:

    def __init__(self, capacity: int):
        # map: key -> Node
        # list: Nodes (key)
        self.m = {}
        self.capacity = capacity
        self.dll = DLL()

    def get(self, key: int) -> int:
        if key in self.m:
            val =  self.m[key].val
            node = self.m[key]
            self.dll.remove(node)
            node = self.dll.insert(node.key, node.val)
            self.m[key] = node
            return val

        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.m:
            node = self.m[key]
            self.dll.remove(node)
        elif len(self.m) >= self.capacity:
            node = self.dll.removeHead()
            del self.m[node.key]
        node = self.dll.insert(key, value)
        self.m[key] = node



            
         
