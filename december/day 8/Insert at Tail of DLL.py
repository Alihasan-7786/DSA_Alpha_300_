class Node:
    def __init__(self, val):
        self.val = val
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None
    def insertAtTail(self, val):
        new_node = Node(val)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = new_node
        new_node.prev = current
    def display(self):
        current = self.head
        while current is not None:
            print(current.val, end=" ")
            current = current.next

dll = DoublyLinkedList()
dll.insertAtTail(10)
dll.insertAtTail(20)
dll.insertAtTail(30)
dll.display()



# Time Complexity: O(n)
# Space Complexity: O(1) per insertion
