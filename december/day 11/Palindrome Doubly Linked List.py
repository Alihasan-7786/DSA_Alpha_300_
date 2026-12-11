class Node:
    def __init__(self, val):
        self.val = val
        self.prev = None
        self.next = None

def isPalindrome(head, tail):
    left = head
    right = tail
    while left is not None and right is not None:
        if left == right or left.prev == right:
            break
        if left.val != right.val:
            return False
        left = left.next
        right = right.prev

    return True

head = Node(1)
second = Node(2)
third = Node(2)
fourth = Node(1)
head.next = second
second.prev = head
second.next = third
third.prev = second
third.next = fourth
fourth.prev = third
tail = fourth
print(isPalindrome(head, tail))



# Time Complexity: O(n)
# Space Complexity: O(1)