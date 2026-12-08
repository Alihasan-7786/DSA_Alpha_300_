class Node:
    def __init__(self, val):
        self.val = val
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
    def insert(self, val):
        new_node = Node(val)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node
    def displayForward(self):
        current = self.head
        while current is not None:
            print(current.val, end=" ")
            current = current.next
    def displayBackward(self):
        current = self.tail
        while current is not None:
            print(current.val, end=" ")
            current = current.prev

dll = DoublyLinkedList()
dll.insert(10)
dll.insert(20)
dll.insert(30)
print("Forward:")
dll.displayForward()
print("\nBackward:")
dll.displayBackward()




# Time Complexity: O(1) for insertion at tail
# Space Complexity: O(n)
