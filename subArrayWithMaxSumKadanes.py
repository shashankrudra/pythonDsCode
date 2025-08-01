'''

Input: nums = [-2,1,-3,4,-1,2,1,-5,4]
Output: 6

Input: nums = [1]
Output: 1

Input: nums = [5,4,-1,7,8]
Output: 23


'''
import sys
min_int = -sys.maxsize - 1

class Solution:
    @staticmethod
    def solve(arr):
        maxSum = min_int

        i, j = 0

        return (arr[i-1:j], maxSum)


if __name__ == "__main__":
    nums = [-2,1,-3,4,-1,2,1,-5,4]
    (newArr, maxSum) = Solution.solve(nums)
    print(f"sub array with max sum is {newArr} max sum is {maxSum}")