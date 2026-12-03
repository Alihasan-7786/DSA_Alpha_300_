class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

def removeNthFromEnd(head, n):
    dummy = Node(0)
    dummy.next = head
    slow = dummy
    fast = dummy
    for i in range(n):
        if fast.next is None:
            return head
        fast = fast.next
    while fast.next is not None:
        slow = slow.next
        fast = fast.next
    slow.next = slow.next.next

    return dummy.next

def printList(head):
    current = head
    while current is not None:
        print(current.val, end=" ")
        current = current.next

head = Node(1)
head.next = Node(2)
head.next.next = Node(3)
head.next.next.next = Node(4)
head.next.next.next.next = Node(5)
head = removeNthFromEnd(head, 2)
printList(head)





# Time Complexity: O(n)
# Space Complexity: O(1)