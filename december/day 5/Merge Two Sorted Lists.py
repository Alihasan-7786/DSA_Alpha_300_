class Node:
    def __init__(self, val):
        self.val = val
        self.next = None

def mergeTwoLists(list1, list2):
    dummy = Node(0)
    current = dummy
    while list1 is not None and list2 is not None:
        if list1.val <= list2.val:
            current.next = list1
            list1 = list1.next
        else:
            current.next = list2
            list2 = list2.next
        current = current.next
    if list1 is not None:
        current.next = list1
    else:
        current.next = list2
    return dummy.next

def printList(head):
    while head is not None:
        print(head.val, end=" ")
        head = head.next

list1 = Node(1)
list1.next = Node(3)
list1.next.next = Node(5)
list2 = Node(2)
list2.next = Node(4)
list2.next.next = Node(6)
result = mergeTwoLists(list1, list2)
printList(result)




# Time Complexity: O(n + m)
# Space Complexity: O(1)