class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

def oddEvenList(head):
    if head is None or head.next is None:
        return head
    odd = head
    even = head.next
    even_head = even
    while even is not None and even.next is not None:
        odd.next = even.next
        odd = odd.next
        even.next = odd.next
        even = even.next
    odd.next = even_head

    return head

def printList(head):
    while head is not None:
        print(head.val, end=" ")
        head = head.next

head = Node(1)
head.next = Node(2)
head.next.next = Node(3)
head.next.next.next = Node(4)
head.next.next.next.next = Node(5)
head = oddEvenList(head)
printList(head)




# Time Complexity: O(n)
# Space Complexity: O(1)