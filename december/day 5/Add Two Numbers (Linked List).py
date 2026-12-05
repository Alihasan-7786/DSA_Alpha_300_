class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

def addTwoNumbers(l1, l2):
    dummy = Node(0)
    current = dummy
    carry = 0
    while l1 is not None or l2 is not None or carry:
        total = carry
        if l1 is not None:
            total += l1.val
            l1 = l1.next
        if l2 is not None:
            total += l2.val
            l2 = l2.next
        carry = total // 10
        digit = total % 10
        current.next = Node(digit)
        current = current.next
    return dummy.next

def printList(head):
    while head is not None:
        print(head.val, end=" ")
        head = head.next

l1 = Node(2)
l1.next = Node(4)
l1.next.next = Node(3)
l2 = Node(5)
l2.next = Node(6)
l2.next.next = Node(4)
result = addTwoNumbers(l1, l2)
printList(result)




# Time Complexity: O(max(n, m))
# Space Complexity: O(max(n, m))