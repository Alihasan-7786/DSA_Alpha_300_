class Node:
    def __init__(self, val):
        self.val = val
        self.prev = None
        self.next = None

def deleteNode(node):
    if node is None or node.next is None:
        return

    next_node = node.next
    node.val = next_node.val
    node.next = next_node.next
    if node.next is not None:
        node.next.prev = node

def display(head):
    current = head
    while current is not None:
        print(current.val, end=" ")
        current = current.next

head = Node(10)
second = Node(20)
third = Node(30)
fourth = Node(40)
head.next = second
second.prev = head
second.next = third
third.prev = second
third.next = fourth
fourth.prev = third
deleteNode(second)
display(head)




# Time Complexity: O(1)
# Space Complexity: O(1)