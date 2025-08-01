import heapq

class MySolution: # Assuming it's part of a class structure
    def fineKthLargest(self, arr, k):
        # 1. Initialize tMinHeap as an empty list
        tMinHeap = []

        # 2. Basic validation for k
        if not (1 <= k <= len(arr)):
            # Handle edge case: k is out of bounds
            # Depending on requirements, you might raise an error or return a specific value
            if not arr: # Handle empty array specifically
                return None
            if k > len(arr):
                # If k is larger than array size, maybe return the largest? Or error?
                # For this problem, it usually implies k <= len(arr)
                raise ValueError(f"k ({k}) is greater than the array size ({len(arr)})")
            if k <= 0:
                raise ValueError(f"k ({k}) must be a positive integer")


        for num in arr:
            # 3. Always push the current number first
            heapq.heappush(tMinHeap, num)

            # 4. If the heap size exceeds k, pop the smallest element
            # This ensures the heap always contains the 'k' largest elements encountered so far
            if len(tMinHeap) > k:
                heapq.heappop(tMinHeap)

        # 5. After iterating through all numbers, the root of the min-heap (index 0)
        # will be the Kth largest element.
        return tMinHeap[0]

# Example Usage (assuming MySolution class)
solution = MySolution()

arr1 = [3, 2, 1, 5, 6, 4]
k1 = 2
print(f"Array: {arr1}, K: {k1}, Kth largest: {solution.fineKthLargest(arr1, k1)}") # Expected: 5

arr2 = [3, 2, 3, 1, 2, 4, 5, 5, 6]
k2 = 4
print(f"Array: {arr2}, K: {k2}, Kth largest: {solution.fineKthLargest(arr2, k2)}") # Expected: 4

arr3 = [7, 6, 5, 4, 3, 2, 1]
k3 = 5
print(f"Array: {arr3}, K: {k3}, Kth largest: {solution.fineKthLargest(arr3, k3)}") # Expected: 3

# Edge case: k=1 (largest element)
arr4 = [10, 5, 20]
k4 = 1
print(f"Array: {arr4}, K: {k4}, Kth largest: {solution.fineKthLargest(arr4, k4)}") # Expected: 20

# Edge case: k=len(arr) (smallest element)
arr5 = [10, 5, 20]
k5 = 3
print(f"Array: {arr5}, K: {k5}, Kth largest: {solution.fineKthLargest(arr5, k5)}") # Expected: 5

# Example of an array with duplicates
arr6 = [1, 2, 3, 2, 1]
k6 = 3
print(f"Array: {arr6}, K: {k6}, Kth largest: {solution.fineKthLargest(arr6, k6)}") # Expected: 2 (The sorted unique values are 1,2,3. The 3rd largest is 1, but we care about overall ranking including duplicates)
                                                                                  # Correct output for [1,1,2,2,3] with k=3 is 2.