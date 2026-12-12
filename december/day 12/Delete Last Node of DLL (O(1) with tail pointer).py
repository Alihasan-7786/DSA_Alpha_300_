class Node:
    def __init__(self, val):
        self.val = val
        self.prev = self.next = None

def deleteLast(head, tail):
    if tail is None:
        return head, tail
    if head == tail:
        return None, None
    tail = tail.prev
    tail.next = None
    return head, tail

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
head, tail = deleteLast(head, c)
display(head)



# Time Complexity: O(1)
# Space Complexity: O(1)