class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

def reverseList(head):
    prev = None
    current = head
    while current:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node

    return prev

def display(head):
    current = head
    while current:
        print(current.val, end=" ")
        current = current.next
head = Node(1)
head.next = Node(2)
head.next.next = Node(3)
head.next.next.next = Node(4)
head.next.next.next.next = Node(5)
head = reverseList(head)
display(head)




# Time Complexity: O(n)
# Space Complexity: O(1)