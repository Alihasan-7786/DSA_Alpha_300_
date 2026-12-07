class Node:
    def __init__(self, val):
        self.val = val
        self.next = None


def isPalindrome(head):
    if head is None or head.next is None:
        return True
    slow = head
    fast = head
    while fast.next is not None and fast.next.next is not None:
        slow = slow.next
        fast = fast.next.next
    prev = None
    current = slow.next
    while current is not None:
        next_node = current.next
        current.next = prev
        prev = current
        current = next_node
    first = head
    second = prev
    while second is not None:
        if first.val != second.val:
            return False
        first = first.next
        second = second.next
    return True

head = Node(1)
head.next = Node(2)
head.next.next = Node(2)
head.next.next.next = Node(1)
print(isPalindrome(head))




# Time Complexity: O(n)
# Space Complexity: O(1)