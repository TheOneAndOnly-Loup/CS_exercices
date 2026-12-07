def binary_search(arr, low, high, x):
    if high >= low:
        # low + (high - low) // 2 is equivalent to (low + high) // 2 in Python.
        # The subtraction form avoids integer overflow in fixed-width languages (C, Java),
        # so it's kept here as a habit/for portability.
        mid = low + (high - low) // 2
        if arr[mid] == x:
            return mid
        elif x < arr[mid]:
            return binary_search(arr, low, mid - 1, x)
        else:
            return binary_search(arr, mid + 1, high, x)
    else:
        return -1

print(binary_search([1, 2, 3, 4, 5, 6, 7, 8, 9], 0, 8, 5))