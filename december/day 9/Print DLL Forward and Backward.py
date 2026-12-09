class Node:
    def __init__(self, val):
        self.val = val
        self.prev = None
        self.next = None

def printForward(head):
    current = head
    while current is not None:
        print(current.val, end=" ")
        current = current.next

def printBackward(tail):
    current = tail
    while current is not None:
        print(current.val, end=" ")
        current = current.prev
head = Node(10)
second = Node(20)
third = Node(30)
head.next = second
second.prev = head
second.next = third
third.prev = second
tail = third
print("Forward:")
printForward(head)
print("\nBackward:")
printBackward(tail)





# Time Complexity: O(n) for each traversal
# Space Complexity: O(1)