class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

def printReverse(head):
    if head is None:
        return

    printReverse(head.next)
    print(head.val, end=" ")

head = Node(1)
head.next = Node(2)
head.next.next = Node(3)
head.next.next.next = Node(4)
printReverse(head)




# Time Complexity: O(n)
# Space Complexity: O(n)