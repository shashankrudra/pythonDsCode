import heapq

class KthLargestSolution:
    heap = []

    def findKth(self, nums, k):
        for num in nums:
            heapq.heappush(self.heap, num)
            if(len(self.heap)>k):
                heapq.heappop(self.heap)
        return self.heap[0]


'''        
cls = KthLargestSolution()
nums = [3, 4, 5, 2, 3, 5, 6]
k = 3
res = cls.findKth(nums, k)
print(f"res {res}")

nums = [3, 9, 105, 200, 30, 5000, -1000]
k = 1
res = cls.findKth(nums, k)
print(f"res {res}")
'''
