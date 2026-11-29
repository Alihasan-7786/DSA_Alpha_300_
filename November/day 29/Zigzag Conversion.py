def convert(s, numRows):
    if numRows == 1 or numRows >= len(s):
        return s
    rows = [""] * numRows
    curr_row = 0
    step = 1
    for ch in s:
        rows[curr_row] += ch
        if curr_row == 0:
            step = 1
        elif curr_row == numRows - 1:
            step = -1
        curr_row += step
    return "".join(rows)

s = "PAYPALISHIRING"
numRows = 3

print(convert(s, numRows))




# Time Complexity: O(n)
# Space Complexity: O(n)