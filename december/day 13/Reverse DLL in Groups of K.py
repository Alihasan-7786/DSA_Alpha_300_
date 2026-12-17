class Node:
    def __init__(self, val):
        self.val = val
        self.prev = self.next = None

def reverseK(head, k):
    prev = None
    current = head
    count = 0
    while current and count < k:
        nxt = current.next
        current.next = prev
        current.prev = nxt
        prev = current
        current = nxt
        count += 1
    if current:
        head.next = reverseK(current, k)
        head.next.prev = head

    return prev

n = int(input())
values = list(map(int, input().split()))
k = int(input())
head = None
tail = None

for x in values[:n]:
    node = Node(x)
    if head is None:
        head = tail = node
    else:
        tail.next = node
        node.prev = tail
        tail = node
head = reverseK(head, k)
while head:
    print(head.val, end=" ")
    head = head.next




# Time Complexity: O(n)
# Space Complexity: O(n/k)