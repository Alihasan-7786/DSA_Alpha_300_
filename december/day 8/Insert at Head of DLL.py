class Node:
    def __init__(self, val):
        self.val = val
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None
    def insertAtHead(self, val):
        new_node = Node(val)
        if self.head is None:
            self.head = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
    def display(self):
        current = self.head
        while current is not None:
            print(current.val, end=" ")
            current = current.next

dll = DoublyLinkedList()
dll.insertAtHead(30)
dll.insertAtHead(20)
dll.insertAtHead(10)
dll.display()




# Time Complexity: O(1)
# Space Complexity: O(1) per insertion
