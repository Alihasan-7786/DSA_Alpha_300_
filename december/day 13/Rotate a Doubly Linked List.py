class Node:
    def __init__(self, val):
        self.val = val
        self.prev = self.next = None

def rotateDLL(head, k):
    if head is None or head.next is None:
        return head
    tail = head
    n = 1
    while tail.next:
        tail = tail.next
        n += 1
    k = k % n
    if k == 0:
        return head
    new_tail = head
    for i in range(n - k - 1):
        new_tail = new_tail.next
    new_head = new_tail.next
    new_tail.next = None
    new_head.prev = None
    tail.next = head
    head.prev = tail

    return new_head

def display(head):
    while head:
        print(head.val, end=" ")
        head = head.next

head = Node(10)
tail = head
for x in [20, 30, 40, 50]:
    new = Node(x)
    tail.next = new
    new.prev = tail
    tail = new
head = rotateDLL(head, 2)
display(head)




# Time Complexity: O(n)
# Space Complexity: O(1)