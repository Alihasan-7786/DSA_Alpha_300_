class Node:
    def __init__(self, val):
        self.val = val
        self.prev = None
        self.next = None

def findTriplets(head, tail, target):
    current = head
    while current is not None:
        left, right = current.next, tail
        while left is not None and right is not None and left != right and left.prev != right:
            total = current.val + left.val + right.val
            if total == target:
                print(current.val, left.val, right.val)
                left, right = left.next, right.prev
            elif total < target:
                left = left.next
            else:
                right = right.prev
        current = current.next

head = Node(1)
tail = head
for x in [2, 3, 4, 5, 6]:
    new = Node(x)
    tail.next = new
    new.prev = tail
    tail = new
findTriplets(head, tail, 9)




# Time Complexity: O(n²)
# Space Complexity: O(1)