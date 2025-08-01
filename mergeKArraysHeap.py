import heapq

def mergeKSortedArrays_heap(arrays):
    """
    Merges k sorted arrays into a single sorted array using a min-heap.

    Args:
        arrays: A list of lists, where each inner list is sorted.

    Returns:
        A single sorted list containing all elements from the input arrays.
    """
    merged_list = []
    min_heap = [] # Stores (value, array_idx, element_idx)

    # 1. Initialize the min-heap with the first element from each array
    for i, arr in enumerate(arrays):
        if arr:  # Only add if the array is not empty
            heapq.heappush(min_heap, (arr[0], i, 0))

    # 2. Extract elements from the heap and add next elements
    while min_heap:
        val, arr_idx, ele_idx = heapq.heappop(min_heap)
        merged_list.append(val)

        # If there are more elements in the array from which 'val' came
        if ele_idx + 1 < len(arrays[arr_idx]):
            next_val = arrays[arr_idx][ele_idx + 1]
            heapq.heappush(min_heap, (next_val, arr_idx, ele_idx + 1))

    return merged_list

# --- Test Cases ---
if __name__ == "__main__":
    arrays1 = [[1, 4, 5], [1, 3, 4], [2, 6]]
    print(f"Merging {arrays1}: {mergeKSortedArrays_heap(arrays1)}") # Expected: [1, 1, 2, 3, 4, 4, 5, 6]

    arrays2 = [[], [1, 2, 3], [4, 5]]
    print(f"Merging {arrays2}: {mergeKSortedArrays_heap(arrays2)}") # Expected: [1, 2, 3, 4, 5]

    arrays3 = [[10, 20], [5, 15], [25, 30], [0, 35]]
    print(f"Merging {arrays3}: {mergeKSortedArrays_heap(arrays3)}") # Expected: [0, 5, 10, 15, 20, 25, 30, 35]

    arrays4 = [[1]]
    print(f"Merging {arrays4}: {mergeKSortedArrays_heap(arrays4)}") # Expected: [1]

    arrays5 = [[], [], []]
    print(f"Merging {arrays5}: {mergeKSortedArrays_heap(arrays5)}") # Expected: []