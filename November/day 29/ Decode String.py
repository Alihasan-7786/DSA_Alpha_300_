def decodeString(s):
    stack = []
    curr_str = ""
    curr_num = 0
    for char in s:
        if char.isdigit():
            curr_num = curr_num * 10 + int(char)
        elif char == "[":
            stack.append((curr_str, curr_num))
            curr_str = ""
            curr_num = 0
        elif char == "]":
            prev_str, repeat_count = stack.pop()
            curr_str = prev_str + curr_str * repeat_count
        else:
            curr_str += char
    return curr_str

s = "3[a2[c]]"
print(decodeString(s))




# Time Complexity: O(n + m), where m is the decoded output length
# Space Complexity: O(n + m)