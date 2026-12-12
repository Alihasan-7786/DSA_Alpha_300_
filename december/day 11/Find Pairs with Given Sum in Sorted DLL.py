class Node:
    def __init__(self, val):
        self.val = val
        self.prev = None
        self.next = None

def findPairs(head, tail, target):
    left, right = head, tail
    while left != right and left.prev != right:
        total = left.val + right.val
        if total == target:
            print(left.val, right.val)
            left, right = left.next, right.prev
        elif total < target:
            left = left.next
        else:
            right = right.prev

head = Node(1)
tail = head
for x in [2, 3, 4, 5, 6]:
    new = Node(x)
    tail.next = new
    new.prev = tail
    tail = new
findPairs(head, tail, 7)



# Time Complexity: O(n)
# Space Complexity: O(1)