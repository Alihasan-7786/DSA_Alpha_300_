class Node:
    def __init__(self, val):
        self.val = val
        self.prev = None
        self.next = None

def deleteNthFromEnd(head, n):
    first = head
    for i in range(n):
        if first is None:
            return head
        first = first.next
    if first is None:
        head = head.next
        if head is not None:
            head.prev = None
        return head

    second = head
    while first.next is not None:
        first = first.next
        second = second.next
    second.prev.next = second.next
    if second.next is not None:
        second.next.prev = second.prev
    return head

def display(head):
    current = head
    while current is not None:
        print(current.val, end=" ")
        current = current.next

head = Node(10)
second = Node(20)
third = Node(30)
fourth = Node(40)
head.next = second
second.prev = head
second.next = third
third.prev = second
third.next = fourth
fourth.prev = third
head = deleteNthFromEnd(head, 2)
display(head)




# Time Complexity: O(n)
# Space Complexity: O(1)