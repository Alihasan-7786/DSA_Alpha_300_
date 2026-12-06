class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

def removeElements(head, val):
    dummy = Node(0)
    dummy.next = head
    current = dummy
    while current.next is not None:
        if current.next.val == val:
            current.next = current.next.next
        else:
            current = current.next
    return dummy.next

def printList(head):
    while head is not None:
        print(head.val, end=" ")
        head = head.next

head = Node(1)
head.next = Node(2)
head.next.next = Node(6)
head.next.next.next = Node(3)
head.next.next.next.next = Node(6)
head = removeElements(head, 6)
printList(head)




# Time Complexity: O(n)
# Space Complexity: O(1)