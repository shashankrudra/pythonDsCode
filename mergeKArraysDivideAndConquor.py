def _merge_two_sorted_arrays(arr1, arr2):
    """
    Merges two sorted arrays into a single sorted array.
    """
    merged = []
    i, j = 0, 0

    while i < len(arr1) and j < len(arr2):
        if arr1[i] < arr2[j]:
            merged.append(arr1[i])
            i += 1
        else:
            merged.append(arr2[j])
            j += 1

    # Append remaining elements from either array (if any)
    merged.extend(arr1[i:])
    merged.extend(arr2[j:])
    return merged

def mergeKSortedArrays_divide_conquer(arrays):
    """
    Merges k sorted arrays into a single sorted array using a divide and conquer approach.

    Args:
        arrays: A list of lists, where each inner list is sorted.

    Returns:
        A single sorted list containing all elements from the input arrays.
    """
    if not arrays:
        return []
    if len(arrays) == 1:
        return arrays[0]

    mid = len(arrays) // 2
    left_merged = mergeKSortedArrays_divide_conquer(arrays[:mid])
    right_merged = mergeKSortedArrays_divide_conquer(arrays[mid:])

    return _merge_two_sorted_arrays(left_merged, right_merged)

# --- Test Cases ---
if __name__ == "__main__":
    print("\n--- Divide and Conquer Method ---")
    arrays1 = [[1, 4, 5], [1, 3, 4], [2, 6]]
    print(f"Merging {arrays1}: {mergeKSortedArrays_divide_conquer(arrays1)}") # Expected: [1, 1, 2, 3, 4, 4, 5, 6]

    arrays2 = [[], [1, 2, 3], [4, 5]]
    print(f"Merging {arrays2}: {mergeKSortedArrays_divide_conquer(arrays2)}") # Expected: [1, 2, 3, 4, 5]

    arrays3 = [[10, 20], [5, 15], [25, 30], [0, 35]]
    print(f"Merging {arrays3}: {mergeKSortedArrays_divide_conquer(arrays3)}") # Expected: [0, 5, 10, 15, 20, 25, 30, 35]

    arrays4 = [[1]]
    print(f"Merging {arrays4}: {mergeKSortedArrays_divide_conquer(arrays4)}") # Expected: [1]

    arrays5 = [[], [], []]
    print(f"Merging {arrays5}: {mergeKSortedArrays_divide_conquer(arrays5)}") # Expected: []