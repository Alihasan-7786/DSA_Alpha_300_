class Node:
    def __init__(self, val):
        self.val = val
        self.prev = None
        self.next = None

def deleteAtPosition(head, pos):
    if head is None or pos < 1:
        return head
    if pos == 1:
        head = head.next
        if head is not None:
            head.prev = None
        return head 
    current = head
    for i in range(pos - 1):
        if current is None:
            return head
        current = current.next
    if current is None:
        return head
    if current.prev is not None:
        current.prev.next = current.next
    if current.next is not None:
        current.next.prev = current.prev

    return head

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
head.next.next.next = Node(40)
head.next.next.next.prev = head.next.next
head = deleteAtPosition(head, 3)
display(head)




# Time Complexity: O(n)
# Space Complexity: O(1)