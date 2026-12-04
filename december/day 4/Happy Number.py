def getNext(num):
    total = 0
    while num > 0:
        digit = num % 10
        total += digit * digit
        num = num // 10
    return total

def isHappy(n):
    slow = n
    fast = n
    while True:
        slow = getNext(slow)
        fast = getNext(getNext(fast))
        if fast == 1:
            return True
        if slow == fast:
            return False

n = 19
print(isHappy(n))




# Time Complexity: O(log n) per digit-sum operation
# Space Complexity: O(1)