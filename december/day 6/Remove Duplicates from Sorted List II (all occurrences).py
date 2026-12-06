class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

def deleteDuplicates(head):
    dummy = Node(0)
    dummy.next = head
    prev = dummy
    current = head
    while current is not None:
        if current.next is not None and current.val == current.next.val:
            value = current.val
            while current is not None and current.val == value:
                current = current.next
            prev.next = current
        else:
            prev = current
            current = current.next
    return dummy.next

def printList(head):
    while head is not None:
        print(head.val, end=" ")
        head = head.next

head = Node(1)
head.next = Node(2)
head.next.next = Node(3)
head.next.next.next = Node(3)
head.next.next.next.next = Node(4)
head.next.next.next.next.next = Node(4)
head.next.next.next.next.next.next = Node(5)
head = deleteDuplicates(head)
printList(head)





# Time Complexity: O(n)
# Space Complexity: O(1)