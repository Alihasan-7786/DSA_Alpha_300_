def compareVersion(version1, version2):
    parts1 = version1.split(".")
    parts2 = version2.split(".")

    i = 0
    j = 0

    while i < len(parts1) or j < len(parts2):
        num1 = 0
        num2 = 0

        if i < len(parts1):
            num1 = int(parts1[i])
            i += 1

        if j < len(parts2):
            num2 = int(parts2[j])
            j += 1

        if num1 < num2:
            return -1
        elif num1 > num2:
            return 1

    return 0


version1 = "1.01"
version2 = "1.001"

print(compareVersion(version1, version2))


# Time Complexity: O(n + m)
# Space Complexity: O(n + m)