def twofind(li, val):  # 二分查找
    left = 0
    right = len(li) - 1
    while left <= right:
        mid = (right + left) // 2
        if li[mid] == val:
            return mid
        elif li[mid] < val:
            left = mid + 1
        else:
            right = mid - 1
    return -1


li = [1, 3, 5, 7, 9, 11, 13, 15]
val = 7
index = twofind(li, val)
print(f"Value {val} found at index: {index}")  # 输出: Value