class Node:
    def __init__(self, val):
        self.val = val
        self.prev = None
        self.next = None

def reverseDLL(head):
    current = head
    new_head = None
    while current is not None:
        current.prev, current.next = current.next, current.prev
        new_head = current
        current = current.prev
    return new_head

def display(head):
    current = head
    while current is not None:
        print(current.val, end=" ")
        current = current.next

head = Node(10)
head.next = Node(20)
head.next.prev = head
head.next.next = Node(30)
head.next.next.prev = head.next
head = reverseDLL(head)
display(head)




# Time Complexity: O(n)
# Space Complexity: O(1)