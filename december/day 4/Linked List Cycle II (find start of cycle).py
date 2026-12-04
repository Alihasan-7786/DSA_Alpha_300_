class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

def detectCycle(head):
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            slow = head
            while slow != fast:
                slow = slow.next
                fast = fast.next

            return slow
    return None

head = Node(1)
head.next = Node(2)
head.next.next = Node(3)
head.next.next.next = Node(4)
head.next.next.next.next = head.next
result = detectCycle(head)
if result is not None:
    print(result.val)
else:
    print("No cycle")




# Time Complexity: O(n)
# Space Complexity: O(1)