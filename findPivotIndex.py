class Solution:

    @staticmethod
    def solve(nums):
        if(nums == None or len(nums) ==0):
            return -1
        if (len(nums) == 1):
            return 0

        numElements = len(nums)
        tIndex = 1

        for tIndex in range(0, numElements):
            suml = sum(nums[0:tIndex])
            sumr = sum(nums[tIndex+1:numElements])
            if(suml == sumr):
                return tIndex

        return -1

    @staticmethod
    def solve2(nums):

        if(nums == None or len(nums) ==0):
            return -1
        if (len(nums) == 1):
            return 0

        numElements = len(nums)
        lSum = [0] * numElements
        rSum = [0] * numElements

        for i in range(1, numElements):
            lSum[i] = lSum[i-1] + nums[i-1]

        for j in range(numElements-2,-1,-1):
            rSum[j] = rSum[j + 1] + nums[j + 1]

        for tIndex in range(0, numElements):
            suml = lSum[tIndex]
            sumr = rSum[tIndex]
            if(suml == sumr):
                return tIndex

        return -1

if __name__ == "__main__":
    nums = [2, 1, -1]
    pivotIndex = Solution.solve2(nums)
    print(pivotIndex)

'''
    Input: nums = [1, 7, 3, 6, 5, 6]
    Output: 3

    Input: nums = [1, 2, 3]
    Output: -1

    Input: nums = [2, 1, -1]
    Output: 0
'''