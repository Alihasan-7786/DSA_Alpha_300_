class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
    def insertAtHead(self, val):
        new_node = Node(val)
        new_node.next = self.head
        self.head = new_node
    def insertAtTail(self, val):
        new_node = Node(val)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
    def display(self):
        current = self.head
        while current:
            print(current.val, end=" ")
            current = current.next

ll = LinkedList()
ll.insertAtHead(20)
ll.insertAtHead(10)
ll.insertAtTail(30)
ll.display()




# Time Complexity: O(n) for tail insertion, O(1) for head insertion
# Space Complexity: O(n)