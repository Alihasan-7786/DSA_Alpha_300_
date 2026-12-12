class Node:
    def __init__(self, val):
        self.val = val
        self.prev = self.next = None

def moveToFront(head, node):
    if head == node:
        return head
    if node.prev:
        node.prev.next = node.next
    if node.next:
        node.next.prev = node.prev
    node.prev = None
    node.next = head
    head.prev = node
    return node

def display(head):
    while head:
        print(head.val, end=" ")
        head = head.next

head = Node(10)
b = Node(20)
c = Node(30)
head.next = b
b.prev, b.next = head, c
c.prev = b
head = moveToFront(head, c)
display(head)



# Time Complexity: O(1)
# Space Complexity: O(1)