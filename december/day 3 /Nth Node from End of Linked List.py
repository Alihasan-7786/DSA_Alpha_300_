class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

def nthFromEnd(head, n):
    slow = head
    fast = head
    for i in range(n):
        if fast is None:
            return None
        fast = fast.next
    while fast is not None:
        slow = slow.next
        fast = fast.next
    return slow

head = Node(1)
head.next = Node(2)
head.next.next = Node(3)
head.next.next.next = Node(4)
head.next.next.next.next = Node(5)
result = nthFromEnd(head, 2)
if result is not None:
    print(result.val)
else:
    print("Invalid position")




# Time Complexity: O(n)
# Space Complexity: O(1)