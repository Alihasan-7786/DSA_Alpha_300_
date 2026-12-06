class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

def deleteDuplicates(head):
    current = head
    while current is not None and current.next is not None:
        if current.val == current.next.val:
            current.next = current.next.next
        else:
            current = current.next
    return head

def printList(head):
    while head is not None:
        print(head.val, end=" ")
        head = head.next

head = Node(1)
head.next = Node(1)
head.next.next = Node(2)
head.next.next.next = Node(3)
head.next.next.next.next = Node(3)
head = deleteDuplicates(head)
printList(head)




# Time Complexity: O(n)
# Space Complexity: O(1)