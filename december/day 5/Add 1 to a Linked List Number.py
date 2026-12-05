class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

def reverse(head):
    prev = None
    current = head
    while current is not None:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    return prev

def addOne(head):
    head = reverse(head)
    current = head
    carry = 1
    prev = None
    while current is not None and carry:
        total = current.val + carry
        current.val = total % 10
        carry = total // 10
        prev = current
        current = current.next
    if carry:
        prev.next = Node(carry)
    return reverse(head)

def printList(head):
    while head is not None:
        print(head.val, end=" ")
        head = head.next

head = Node(1)
head.next = Node(2)
head.next.next = Node(9)
head = addOne(head)
printList(head)




# Time Complexity: O(n)
# Space Complexity: O(1)