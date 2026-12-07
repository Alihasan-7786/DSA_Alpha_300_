class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

def swapPairs(head):
    dummy = Node(0)
    dummy.next = head
    current = dummy
    while current.next is not None and current.next.next is not None:
        first = current.next
        second = first.next
        first.next = second.next
        second.next = first
        current.next = second
        current = first
    return dummy.next

def printList(head):
    while head is not None:
        print(head.val, end=" ")
        head = head.next

head = Node(1)
head.next = Node(2)
head.next.next = Node(3)
head.next.next.next = Node(4)
head = swapPairs(head)
printList(head)




# Time Complexity: O(n)
# Space Complexity: O(1)