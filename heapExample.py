import heapq

# Create an empty heap
heap = []

#numbers = [5, 8, 2, 1, 9]
numbers = [3, 4, 5, 2, 3, 5, 6]

for num in numbers:
    # Add elements to the heap
    heapq.heappush(heap, num)


# Get the smallest element without removing it
print(f"Current smallest element: {heap[0]}")

# Remove and return the smallest element
smallest = heapq.heappop(heap)
print(f"Smallest element: {smallest}")


# Convert a list into a heap in-place
heapq.heapify(numbers)
print(f"Heapified list: {numbers}")