class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

def reverseBetween(head, m, n):
    if head is None or m == n:
        return head

    dummy = Node(0)
    dummy.next = head

    prev = dummy
    for _ in range(m - 1):
        prev = prev.next
    current = prev.next
    for _ in range(n - m):
        next_node = current.next
        current.next = next_node.next
        next_node.next = prev.next
        prev.next = next_node
    return dummy.next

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
head = reverseBetween(head, 2, 4)
display(head)




# Time Complexity: O(n)
# Space Complexity: O(1)