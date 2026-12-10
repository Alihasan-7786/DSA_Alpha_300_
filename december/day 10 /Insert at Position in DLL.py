class Node:
    def __init__(self, val):
        self.val = val
        self.prev = None
        self.next = None

def insertAtPosition(head, val, pos):
    new_node = Node(val)
    if pos < 1:
        return head

    if pos == 1:
        new_node.next = head
        if head is not None:
            head.prev = new_node

        return new_node

    current = head
    for i in range(pos - 2):
        if current is None:
            return head
        current = current.next
    if current is None:
        return head

    new_node.next = current.next
    new_node.prev = current
    if current.next is not None:
        current.next.prev = new_node
    current.next = new_node

    return head

def display(head):
    current = head
    while current is not None:
        print(current.val, end=" ")
        current = current.next

head = Node(10)
head.next = Node(20)
head.next.prev = head
head.next.next = Node(30)
head.next.next.prev = head.next
head = insertAtPosition(head, 25, 3)
display(head)




# Time Complexity: O(n)
# Space Complexity: O(1)