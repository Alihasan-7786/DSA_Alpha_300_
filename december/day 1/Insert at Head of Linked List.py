class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

def insertAtHead(head, val):
    new_node = Node(val)
    new_node.next = head
    head = new_node
    return head

def display(head):
    current = head
    while current:
        print(current.val, end=" ")
        current = current.next

head = Node(20)
head.next = Node(30)
head = insertAtHead(head, 10)
display(head)




# Time Complexity: O(1)
# Space Complexity: O(1)