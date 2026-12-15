class Node:
    def __init__(self, val):
        self.val = val
        self.prev = self.next = self.random = None

def cloneDLL(head):
    copies = {}
    current = head
    while current:
        copies[current] = Node(current.val)
        current = current.next
    current = head
    while current:
        copy = copies[current]
        copy.next = copies.get(current.next)
        copy.prev = copies.get(current.prev)
        copy.random = copies.get(current.random)
        current = current.next

    return copies.get(head)

head = Node(10)
b = Node(20)
c = Node(30)
head.next = b
b.prev = head
b.next = c
c.prev = b
head.random = c
b.random = head
c.random = b
copy = cloneDLL(head)
while copy:
    print(copy.val, end=" ")
    copy = copy.next




# Time Complexity: O(n)
# Space Complexity: O(n)