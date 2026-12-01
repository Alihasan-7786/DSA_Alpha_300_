class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

def countNodes(head):
    count = 0
    current = head
    while current:
        count += 1
        current = current.next
    return count



head = Node(10)
head.next = Node(20)
head.next.next = Node(30)
head.next.next.next = Node(40)
print(countNodes(head))





# Time Complexity: O(n)
# Space Complexity: O(1)