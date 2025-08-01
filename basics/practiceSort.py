
class SortSolutions:
    @staticmethod
    def bubbleSort(arr):
        n = len(arr)
        for i in range(n-1):
            swapped = False
            for j in range(n-i-1):
                if arr[j] > arr[j+1]:
                    arr[j], arr[j+1] = arr[j+1], arr[j]
                    swapped = True
            if not swapped:
                break
        return arr

    @staticmethod
    def selectionSort(arr):
        n = len(arr)

        # Traverse through all array elements
        for i in range(n - 1):
            # Find the minimum element in the remaining unsorted array
            min_idx = i

            # Inner loop to find the minimum element in arr[i+1...n-1]
            for j in range(i + 1, n):
                if arr[j] < arr[min_idx]:
                    min_idx = j

            # Swap the found minimum element with the first element of the unsorted part
            # This effectively moves the smallest element to its correct sorted position
            arr[i], arr[min_idx] = arr[min_idx], arr[i]

        return arr


    @staticmethod
    def insertionSort(arr):
        n = len(arr)

        # Traverse through 1 to n (start from the second element, as the first is considered sorted)
        for i in range(1, n):
            # Pick the current element to be inserted
            key = arr[i]

            # Move elements of arr[0...i-1], that are greater than key,
            # to one position ahead of their current position
            j = i - 1
            while j >= 0 and key < arr[j]:
                arr[j + 1] = arr[j]  # Shift element to the right
                j -= 1

            # Place key at its correct position
            arr[j + 1] = key
        return arr

    @staticmethod
    def quickSort(arr):

        st = 0
        end = len(arr)

        if(end <= 1):
            return arr

        pivotIndex = st + end // 2
        pivotEl = arr[pivotIndex]
        leftArr = [x for x in arr if x < pivotEl]
        midArr = [x for x in arr if x == pivotEl]
        rightArr = [x for x in arr if x > pivotEl]

        sortedArr = SortSolutions.quickSort(leftArr) + midArr + SortSolutions.quickSort(rightArr)

        return sortedArr

    @staticmethod
    def mergeSort(arr):
        if len(arr) <= 1:
            return arr  # Base case: a list with 0 or 1 element is already sorted

        # 1. Divide: Find the middle point and divide the list into two halves
        mid = len(arr) // 2
        left_half = arr[:mid]
        right_half = arr[mid:]

        # 2. Conquer: Recursively sort the two halves
        left_sorted = SortSolutions.merge_sort(left_half)
        right_sorted = SortSolutions.merge_sort(right_half)

        # 3. Combine: Merge the sorted halves
        return SortSolutions.merge(left_sorted, right_sorted)
 

    @staticmethod
    def merge(left, right):
        merged_list = []
        i = 0  # Pointer for the left list
        j = 0  # Pointer for the right list

        # Compare elements from both lists and append the smaller one
        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                merged_list.append(left[i])
                i += 1
            else:
                merged_list.append(right[j])
                j += 1

        # Append any remaining elements from the left list (if any)
        while i < len(left):
            merged_list.append(left[i])
            i += 1

        # Append any remaining elements from the right list (if any)
        while j < len(right):
            merged_list.append(right[j])
            j += 1

        return merged_list

'''
nums = [3, 4, 5, 190, 2, 3, 5, 6,9]
print(f"input arr: {nums}")
SortSolutions.insertionSort(nums)
print(f"sorted arr: {nums}")

# SELECTION SORT 
my_list1 = [64, 25, 12, 22, 11]
print(f"Original list 1: {my_list1}")
SortSolutions.selectionSort(my_list1)
print(f"Sorted list 1:   {my_list1}\n")


# QUICK SORT
my_list1 = [64, 25, 12, 22, 11]
print(f"Original list 1: {my_list1}")
sortedList = SortSolutions.quickSort(my_list1)
print(f"Sorted list 1:   {sortedList}\n")
'''

# MERGE SORT
my_list1 = [64, 25, 12, 22, 11]
print(f"Original list 1: {my_list1}")
sortedList = SortSolutions.mergeSort(my_list1)
print(f"Sorted list 1:   {sortedList}\n")