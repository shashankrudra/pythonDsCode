'''
Input: target = 7, nums = [2,3,1,2,4,3]
Output: 2
Explanation: The subarray [4,3] has the minimal length under the condition.

'''

class Solution:

    @staticmethod
    def solve(arr, target):
        windowSt = 0
        arrLen = len(arr)

        for windowSize in range(1, arrLen):
            for i in range(windowSt, arrLen - windowSize -1):
                windowEd = windowSt + windowSize
                subArr = arr[windowSt:windowEd]
                sumSubArr = sum(subArr)
                if(sumSubArr == target):
                    return windowSize

        return 0


if __name__ == "__main__":
    arr = [2,3,1,2,4,3]
    target = 7
    resLen = Solution.solve(arr, target)
    print(resLen)